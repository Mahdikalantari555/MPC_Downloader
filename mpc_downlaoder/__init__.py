import sys
import os
sys.path.append(os.path.dirname(__file__))

def classFactory(iface):
    from .mpc_downlaoder import MPCDownloader
    return MPCDownloader(iface)

# Register processing provider
def serverClassFactory(serverIface):
    """Required for QGIS Server - not implemented."""
    pass