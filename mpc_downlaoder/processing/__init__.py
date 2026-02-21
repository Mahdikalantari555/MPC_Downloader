"""
MPC Downloader Processing Module

This module provides QGIS processing algorithms for downloading data from
Microsoft Planetary Computer (MPC) collections.
"""

from .provider import MPCDownloaderProvider

__all__ = ['MPCDownloaderProvider']