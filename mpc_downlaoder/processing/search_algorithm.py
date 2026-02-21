"""
MPC Search Algorithm

This module provides a QGIS processing algorithm for searching MPC (Microsoft Planetary Computer) data.
"""

from qgis.core import (
    QgsProcessingAlgorithm,
    QgsProcessingParameterString,
    QgsProcessingParameterNumber,
    QgsProcessingParameterExtent,
    QgsProcessingParameterDateTime,
    QgsProcessingParameterFeatureSink,
    QgsProcessingOutputVectorLayer,
    QgsFeature,
    QgsGeometry,
    QgsFields,
    QgsField,
    QgsWkbTypes,
    QgsProcessingException,
    QgsMessageLog,
    Qgis
)
from qgis.PyQt.QtCore import QVariant, QDateTime
from datetime import datetime
import mpcdl
from mpcdl import search_mpc_collection


class MPCSearchAlgorithm(QgsProcessingAlgorithm):
    """
    Processing algorithm for searching MPC data collections.
    """

    # Input parameters
    COLLECTION = 'COLLECTION'
    EXTENT = 'EXTENT'
    START_DATE = 'START_DATE'
    END_DATE = 'END_DATE'
    MAX_CLOUD_COVER = 'MAX_CLOUD_COVER'
    LIMIT = 'LIMIT'

    # Outputs
    OUTPUT = 'OUTPUT'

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
                'Search Extent (Bounding Box)',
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

        # Limit parameter
        self.addParameter(
            QgsProcessingParameterNumber(
                self.LIMIT,
                'Maximum Results',
                type=QgsProcessingParameterNumber.Integer,
                minValue=1,
                maxValue=1000,
                defaultValue=50
            )
        )

        # Output
        self.addParameter(
            QgsProcessingParameterFeatureSink(
                self.OUTPUT,
                'Search Results'
            )
        )

    def name(self):
        """Return the algorithm name."""
        return 'mpcsearch'

    def displayName(self):
        """Return the algorithm display name."""
        return 'Search MPC Data'

    def group(self):
        """Return the algorithm group."""
        return 'MPC Downloader'

    def groupId(self):
        """Return the algorithm group ID."""
        return 'mpcdownloader'

    def shortHelpString(self):
        """Return a short help string."""
        return '''
        Search for data in Microsoft Planetary Computer collections.

        This algorithm searches for satellite imagery and other geospatial data
        in the Microsoft Planetary Computer STAC catalog based on collection,
        spatial extent, temporal range, and cloud cover criteria.
        '''

    def createInstance(self):
        """Create a new instance of the algorithm."""
        return MPCSearchAlgorithm()

    def processAlgorithm(self, parameters, context, feedback):
        """Execute the algorithm."""

        # Get parameters
        collection = self.parameterAsString(parameters, self.COLLECTION, context)
        extent = self.parameterAsExtent(parameters, self.EXTENT, context)
        start_date = self.parameterAsDateTime(parameters, self.START_DATE, context)
        end_date = self.parameterAsDateTime(parameters, self.END_DATE, context)
        max_cloud_cover = self.parameterAsInt(parameters, self.MAX_CLOUD_COVER, context)
        limit = self.parameterAsInt(parameters, self.LIMIT, context)

        feedback.pushInfo(f'Searching collection: {collection}')

        # Prepare search parameters
        bbox = None
        if extent:
            bbox = [extent.xMinimum(), extent.yMinimum(), extent.xMaximum(), extent.yMaximum()]
            feedback.pushInfo(f'Using extent: {bbox}')

        # Convert QDateTime to datetime
        start_datetime = start_date.toPyDateTime()
        end_datetime = end_date.toPyDateTime()

        datetime_range = f"{start_datetime.isoformat()}/{end_datetime.isoformat()}"
        feedback.pushInfo(f'Date range: {datetime_range}')
        feedback.pushInfo(f'Max cloud cover: {max_cloud_cover}%')

        # Perform search
        feedback.setProgressText('Searching MPC collection...')
        feedback.setProgress(10)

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

        feedback.setProgress(50)
        feedback.pushInfo(f'Found {len(items)} items')

        if not items:
            feedback.reportError('No items found matching the search criteria')
            return {}

        # Create output layer
        feedback.setProgressText('Creating output layer...')

        # Define fields
        fields = QgsFields()
        fields.append(QgsField('item_id', QVariant.String))
        fields.append(QgsField('collection', QVariant.String))
        fields.append(QgsField('datetime', QVariant.DateTime))
        fields.append(QgsField('cloud_cover', QVariant.Double))
        fields.append(QgsField('bbox', QVariant.String))

        # Create sink
        (sink, dest_id) = self.parameterAsSink(
            parameters,
            self.OUTPUT,
            context,
            fields,
            QgsWkbTypes.Polygon,
            extent.crs() if extent else None
        )

        # Add features
        for i, item in enumerate(items):
            if feedback.isCanceled():
                break

            feature = QgsFeature(fields)

            # Set geometry from item footprint
            if hasattr(item, 'geometry') and item.geometry:
                from shapely.geometry import shape
                geom = shape(item.geometry)
                qgis_geom = QgsGeometry.fromWkt(geom.wkt)
                feature.setGeometry(qgis_geom)

            # Set attributes
            cloud_cover = item.properties.get('eo:cloud_cover', 0)
            datetime_str = item.datetime.isoformat() if item.datetime else None

            feature.setAttribute('item_id', item.id)
            feature.setAttribute('collection', collection)
            feature.setAttribute('datetime', item.datetime)
            feature.setAttribute('cloud_cover', cloud_cover)
            feature.setAttribute('bbox', str(item.bbox) if item.bbox else None)

            sink.addFeature(feature, QgsFeatureSink.FastInsert)

            # Update progress
            progress = 50 + (i / len(items)) * 50
            feedback.setProgress(int(progress))

        feedback.setProgress(100)
        feedback.pushInfo(f'Created layer with {len(items)} features')

        return {self.OUTPUT: dest_id}