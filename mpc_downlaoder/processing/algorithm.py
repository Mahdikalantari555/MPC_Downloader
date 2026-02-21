"""
MPC Download Algorithm

This module provides a QGIS processing algorithm for downloading MPC (Microsoft Planetary Computer) data.
"""

from qgis.core import (
    QgsProcessingAlgorithm,
    QgsProcessingParameterString,
    QgsProcessingParameterNumber,
    QgsProcessingParameterExtent,
    QgsProcessingParameterDateTime,
    QgsProcessingParameterFolderDestination,
    QgsProcessingParameterMultipleLayers,
    QgsProcessingParameterBoolean,
    QgsProcessingParameterEnum,
    QgsProcessingOutputMultipleLayers,
    QgsProcessingOutputFolder,
    QgsProcessingException,
    QgsMessageLog,
    Qgis,
    QgsVectorLayer,
    QgsRasterLayer,
    QgsMapLayer
)
from qgis.PyQt.QtCore import QDateTime
from datetime import datetime
import os
from pathlib import Path
import mpcdl
from mpcdl import search_mpc_collection, download_stac_assets_clipped, download_collection_metadata, get_mpc_item
from mpcdl.stac import MPCSTACClient
from mpcdl.utils import create_full_mtl_json


class MPCDownloadAlgorithm(QgsProcessingAlgorithm):
    """
    Processing algorithm for downloading MPC data.
    """

    # Input parameters
    COLLECTION = 'COLLECTION'
    EXTENT = 'EXTENT'
    START_DATE = 'START_DATE'
    END_DATE = 'END_DATE'
    MAX_CLOUD_COVER = 'MAX_CLOUD_COVER'
    BANDS = 'BANDS'
    OUTPUT_DIR = 'OUTPUT_DIR'
    CLIP_TO_EXTENT = 'CLIP_TO_EXTENT'
    STACK_BANDS = 'STACK_BANDS'
    RESOLUTION = 'RESOLUTION'
    LIMIT = 'LIMIT'

    # Outputs
    OUTPUT_LAYERS = 'OUTPUT_LAYERS'
    OUTPUT_FOLDER = 'OUTPUT_FOLDER'

    def initAlgorithm(self, config=None):
        """Initialize the algorithm parameters."""

        # Collection parameter
        self.addParameter(
            QgsProcessingParameterString(
                self.COLLECTION,
                'Collection',
                defaultValue='sentinel-2-l2a'
            )
        )

        # Extent parameter
        self.addParameter(
            QgsProcessingParameterExtent(
                self.EXTENT,
                'Download Extent (Bounding Box)',
                optional=True
            )
        )

        # Date parameters
        self.addParameter(
            QgsProcessingParameterDateTime(
                self.START_DATE,
                'Start Date',
                type=QgsProcessingParameterDateTime.DateTime,
                defaultValue=QDateTime(2025, 1, 1, 0, 0, 0)
            )
        )

        self.addParameter(
            QgsProcessingParameterDateTime(
                self.END_DATE,
                'End Date',
                type=QgsProcessingParameterDateTime.DateTime,
                defaultValue=QDateTime(2025, 12, 31, 23, 59, 59)
            )
        )

        # Cloud cover parameter
        self.addParameter(
            QgsProcessingParameterNumber(
                self.MAX_CLOUD_COVER,
                'Maximum Cloud Cover (%)',
                type=QgsProcessingParameterNumber.Integer,
                minValue=0,
                maxValue=100,
                defaultValue=20
            )
        )

        # Bands parameter
        self.addParameter(
            QgsProcessingParameterString(
                self.BANDS,
                'Bands to Download (comma-separated)',
                defaultValue='B02,B03,B04,B08',
                optional=True
            )
        )

        # Output directory
        self.addParameter(
            QgsProcessingParameterFolderDestination(
                self.OUTPUT_DIR,
                'Output Directory'
            )
        )

        # Clip to extent
        self.addParameter(
            QgsProcessingParameterBoolean(
                self.CLIP_TO_EXTENT,
                'Clip to Extent',
                defaultValue=True
            )
        )

        # Stack bands
        self.addParameter(
            QgsProcessingParameterBoolean(
                self.STACK_BANDS,
                'Stack Bands into Multi-band TIFF',
                defaultValue=False
            )
        )

        # Resolution
        self.addParameter(
            QgsProcessingParameterNumber(
                self.RESOLUTION,
                'Resolution (meters)',
                type=QgsProcessingParameterNumber.Double,
                minValue=1.0,
                maxValue=1000.0,
                defaultValue=10.0
            )
        )

        # Limit parameter
        self.addParameter(
            QgsProcessingParameterNumber(
                self.LIMIT,
                'Maximum Items to Download',
                type=QgsProcessingParameterNumber.Integer,
                minValue=1,
                maxValue=100,
                defaultValue=10
            )
        )

        # Outputs
        self.addOutput(
            QgsProcessingOutputMultipleLayers(
                self.OUTPUT_LAYERS,
                'Downloaded Layers'
            )
        )

        self.addOutput(
            QgsProcessingOutputFolder(
                self.OUTPUT_FOLDER,
                'Output Folder'
            )
        )

    def name(self):
        """Return the algorithm name."""
        return 'mpcdownload'

    def displayName(self):
        """Return the algorithm display name."""
        return 'Download MPC Data'

    def group(self):
        """Return the algorithm group."""
        return 'MPC Downloader'

    def groupId(self):
        """Return the algorithm group ID."""
        return 'mpcdownloader'

    def shortHelpString(self):
        """Return a short help string."""
        return '''
        Download data from Microsoft Planetary Computer collections.

        This algorithm searches for and downloads satellite imagery and other
        geospatial data from the Microsoft Planetary Computer STAC catalog.
        Data can be clipped to a specified extent and bands can be stacked
        into multi-band TIFF files.
        '''

    def createInstance(self):
        """Create a new instance of the algorithm."""
        return MPCDownloadAlgorithm()

    def processAlgorithm(self, parameters, context, feedback):
        """Execute the algorithm."""

        # Get parameters
        collection = self.parameterAsString(parameters, self.COLLECTION, context)
        extent = self.parameterAsExtent(parameters, self.EXTENT, context)
        start_date = self.parameterAsDateTime(parameters, self.START_DATE, context)
        end_date = self.parameterAsDateTime(parameters, self.END_DATE, context)
        max_cloud_cover = self.parameterAsInt(parameters, self.MAX_CLOUD_COVER, context)
        bands_str = self.parameterAsString(parameters, self.BANDS, context)
        output_dir = self.parameterAsString(parameters, self.OUTPUT_DIR, context)
        clip_to_extent = self.parameterAsBoolean(parameters, self.CLIP_TO_EXTENT, context)
        stack_bands = self.parameterAsBoolean(parameters, self.STACK_BANDS, context)
        resolution = self.parameterAsDouble(parameters, self.RESOLUTION, context)
        limit = self.parameterAsInt(parameters, self.LIMIT, context)

        feedback.pushInfo(f'Downloading from collection: {collection}')

        # Parse bands
        selected_bands = [band.strip() for band in bands_str.split(',') if band.strip()]
        feedback.pushInfo(f'Selected bands: {", ".join(selected_bands)}')

        # Prepare search parameters
        bbox = None
        if extent and clip_to_extent:
            bbox = [extent.xMinimum(), extent.yMinimum(), extent.xMaximum(), extent.yMaximum()]
            feedback.pushInfo(f'Using extent: {bbox}')
            # DEBUG: Log bbox CRS assumption
            feedback.pushInfo('DEBUG: Assuming bbox is in WGS84, but it may be in map CRS - check for CRS mismatch')
            # Get project CRS for potential reprojection
            project_crs = context.project().crs()
            feedback.pushInfo(f'DEBUG: Project CRS: {project_crs.authid()}')
            if not project_crs.isGeographic():
                feedback.pushInfo('DEBUG: Project CRS is projected, bbox may need reprojection to WGS84')
                # Reproject bbox to WGS84
                from mpcdl.utils import get_map_extent_bbox_wgs84
                try:
                    bbox_wgs84 = get_map_extent_bbox_wgs84(extent, project_crs)
                    feedback.pushInfo(f'DEBUG: Reprojected bbox to WGS84: {bbox_wgs84}')
                    bbox = bbox_wgs84
                except Exception as e:
                    feedback.reportError(f'Failed to reproject bbox to WGS84: {e}')
                    bbox = None
            else:
                feedback.pushInfo('DEBUG: Project CRS is geographic, assuming bbox is WGS84')

        # Convert QDateTime to datetime
        start_datetime = start_date.toPyDateTime()
        end_datetime = end_date.toPyDateTime()

        datetime_range = f"{start_datetime.isoformat()}/{end_datetime.isoformat()}"
        feedback.pushInfo(f'Date range: {datetime_range}')

        # Search for items
        feedback.setProgressText('Searching for items...')
        feedback.setProgress(5)

        try:
            items = search_mpc_collection(
                collection=collection,
                bbox=bbox,
                datetime_range=datetime_range,
                limit=limit,
                max_cloud_cover=max_cloud_cover,
                require_full_bbox_coverage=True
            )
        except Exception as e:
            raise QgsProcessingException(f'Search failed: {str(e)}')

        feedback.setProgress(20)
        feedback.pushInfo(f'Found {len(items)} items to download')

        if not items:
            feedback.reportError('No items found matching the search criteria')
            return {}

        # Download items
        downloaded_files = []
        total_items = len(items)

        for i, item in enumerate(items):
            if feedback.isCanceled():
                break

            feedback.setProgressText(f'Downloading item {i+1}/{total_items}: {item.id}')
            progress = 20 + (i / total_items) * 70
            feedback.setProgress(int(progress))

            try:
                # Get STAC item
                stac_item = get_mpc_item(item.id, collection)
                if not stac_item:
                    feedback.reportError(f'Could not retrieve STAC item: {item.id}')
                    continue

                # Determine output directory for this item
                if stack_bands:
                    item_output_dir = output_dir
                else:
                    item_output_dir = os.path.join(output_dir, item.id)

                # Download bands only (metadata is handled separately)
                if clip_to_extent and bbox:
                    result = download_stac_assets_clipped(
                        stac_items=[stac_item],
                        asset_keys=selected_bands,  # Only download bands, not metadata
                        bbox=bbox,
                        output_dir=item_output_dir,
                        resolution=resolution,
                        stack_bands=stack_bands
                    )
                else:
                    # Download without clipping
                    client = MPCSTACClient()
                    signed_urls = client.get_signed_urls(stac_item)
                    result = mpcdl.download_stac_assets(
                        item_assets=signed_urls,
                        output_dir=item_output_dir,
                        asset_keys=selected_bands  # Only download bands, not metadata
                    )

                # Collect downloaded files
                if isinstance(result, dict):
                    downloaded_files.extend(result.values())
                elif isinstance(result, (str, Path)):
                    downloaded_files.append(str(result))

                # Download metadata files separately (always overwrites)
                feedback.pushInfo(f'Downloading metadata files for item {item.id}')
                metadata_files = download_collection_metadata(
                    stac_item,
                    collection,
                    item_output_dir,
                    progress_callback=lambda current, total, name: feedback.setProgressText(f'Downloading metadata: {name}')
                )
                if metadata_files:
                    feedback.pushInfo(f'Downloaded {len(metadata_files)} metadata files')
                    # Add metadata files to downloaded_files
                    downloaded_files.extend(metadata_files.values())
                else:
                    feedback.pushInfo('No metadata files found or downloaded')

                # Create comprehensive MTL.json metadata file from STAC item properties
                feedback.pushInfo(f'Creating comprehensive MTL.json for item {item.id}')
                mtl_success = create_full_mtl_json(stac_item, result, item_output_dir)
                if mtl_success:
                    feedback.pushInfo(f'Successfully created MTL.json for item {item.id}')
                else:
                    feedback.reportError(f'Failed to create MTL.json for item {item.id}')

            except Exception as e:
                feedback.reportError(f'Failed to download item {item.id}: {str(e)}')
                continue

        feedback.setProgress(90)
        feedback.pushInfo(f'Successfully downloaded {len(downloaded_files)} files')

        # Create output layers list (for TIFF files)
        output_layers = []
        for file_path in downloaded_files:
            if str(file_path).lower().endswith(('.tif', '.tiff')):
                # Create a raster layer
                layer = QgsRasterLayer(file_path, os.path.basename(file_path))
                if layer.isValid():
                    output_layers.append(layer)

        feedback.setProgress(100)

        return {
            self.OUTPUT_LAYERS: output_layers,
            self.OUTPUT_FOLDER: output_dir
        }