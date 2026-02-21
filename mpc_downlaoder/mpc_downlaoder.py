from qgis.PyQt.QtWidgets import QAction
from qgis.core import QgsApplication
from .mpc_downlaoder_dialog import MPCDownloaderDialog
from .processing.provider import MPCDownloaderProvider
import mpcdl

class MPCDownloader:
    def __init__(self, iface):
        self.iface = iface
        self.dialog = None
        self.provider = None

    def initGui(self):
        # Register processing provider
        self.provider = MPCDownloaderProvider()
        if not QgsApplication.processingRegistry().addProvider(self.provider):
            print("Failed to register MPC Downloader processing provider")

        # Create dialog action
        self.action = QAction("MPC Downloader", self.iface.mainWindow())
        self.action.triggered.connect(self.run)
        self.iface.addToolBarIcon(self.action)
        self.iface.addPluginToMenu("&MPC", self.action)

    def unload(self):
        # Unregister processing provider
        if self.provider:
            QgsApplication.processingRegistry().removeProvider(self.provider)
            self.provider = None

        # Remove dialog action
        self.iface.removeToolBarIcon(self.action)
        self.iface.removePluginMenu("&MPC", self.action)

    def run(self):
        if not self.dialog:
            self.dialog = MPCDownloaderDialog(self.iface.mainWindow(), self.iface)
        self.dialog.show()