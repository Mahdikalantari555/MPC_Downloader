"""
MPC Downloader Processing Provider

This module provides a QGIS processing provider for MPC (Microsoft Planetary Computer) data downloading.
"""

from qgis.core import (
    QgsProcessingProvider,
    QgsMessageLog,
    Qgis
)
from qgis.PyQt.QtGui import QIcon
from .algorithm import MPCDownloadAlgorithm
from .search_algorithm import MPCSearchAlgorithm


class MPCDownloaderProvider(QgsProcessingProvider):
    """
    Processing provider for MPC Downloader algorithms.
    """

    def __init__(self):
        super().__init__()

    def load(self):
        """Load the provider."""
        self.refreshAlgorithms()
        return True

    def unload(self):
        """Unload the provider."""
        pass

    def id(self):
        """Return the provider ID."""
        return 'mpcdownloader'

    def name(self):
        """Return the provider name."""
        return 'MPC Downloader'

    def longName(self):
        """Return the provider long name."""
        return 'Microsoft Planetary Computer Downloader'

    def icon(self):
        """Return the provider icon."""
        return QIcon(':/plugins/mpc_downlaoder/icon.png')

    def loadAlgorithms(self):
        """Load all algorithms provided by this provider."""
        self.addAlgorithm(MPCDownloadAlgorithm())
        self.addAlgorithm(MPCSearchAlgorithm())

    def supportedOutputTableExtensions(self):
        """Return supported output table extensions."""
        return []

    def supportedOutputVectorLayerExtensions(self):
        """Return supported output vector layer extensions."""
        return ['gpkg', 'shp', 'geojson']

    def supportedOutputRasterLayerExtensions(self):
        """Return supported output raster layer extensions."""
        return ['tif', 'tiff']

    def versionInfo(self):
        """Return version information."""
        return '1.0.0'