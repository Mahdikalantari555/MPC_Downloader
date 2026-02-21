# MPCDownloader QGIS Plugin

A QGIS plugin for downloading and loading remote sensed data from Microsoft Planetary Computer (MPC) directly into QGIS. This plugin leverages the `mpcdl` Python package to provide a user-friendly interface for searching STAC collections, downloading assets, and loading data as QGIS layers.

## Features

- **STAC Collection Search**: Search Microsoft Planetary Computer STAC collections (e.g., Sentinel-2, Landsat) by spatial extent, date range, and other parameters
- **Multi-threaded Downloads**: Efficient parallel downloading of multiple assets with configurable thread count
- **Progress Tracking**: Real-time progress bars and status updates during downloads
- **Error Handling**: Robust error handling with detailed logging and user feedback
- **QGIS Integration**: Automatic loading of downloaded data as raster layers in QGIS
- **Clipping Support**: Download and clip data to specific bounding boxes
- **Preprocessing**: Optional preprocessing including reprojection, resampling, and band stacking
- **Flexible ROI Selection**: Multiple methods for defining Region of Interest (bounding box, QGIS layers, or external files)
- **Layer Integration**: Direct use of QGIS vector layers as ROI for seamless workflow

## Installation

### Prerequisites

- **QGIS**: Version 3.28 or later
- **Python Dependencies**: The plugin requires the `mpcdl` package and its dependencies:
  - `pystac-client`
  - `planetary-computer`
  - `stackstac`
  - `rioxarray`
  - `geopandas`
  - `rasterio`
  - `tqdm`
  - `requests`

### Installing Dependencies

Before installing the plugin, ensure the required Python packages are installed with compatible versions:

```bash
pip install -r mpc_downlaoder/requirements.txt
```

Or manually install with pinned versions:

```bash
pip install numpy==1.26.4 rioxarray==0.19.0 rasterio==1.4.3 geopandas==1.1.1 xarray==2025.10.1 stackstac==0.5.1 pystac-client==0.9.0 planetary-computer==1.0.0 pystac==1.10.0 shapely==2.1.2 pyproj==3.7.2 requests tqdm python-dotenv==1.1.1
```

### Plugin Installation

1. Download or clone the plugin repository
2. Copy the `mpc_downlaoder` folder to your QGIS plugins directory:
   - **Windows**: `C:\Users\<username>\AppData\Roaming\QGIS\QGIS3\profiles\default\python\plugins`
   - **Linux**: `~/.local/share/QGIS/QGIS3/profiles/default/python/plugins`
   - **macOS**: `~/Library/Application Support/QGIS/QGIS3/profiles/default/python/plugins`
3. Restart QGIS
4. Enable the plugin in **Plugins > Manage and Install Plugins**
5. The "MPC Downloader" tool will appear in the QGIS toolbar

## Usage

### Basic Workflow

1. **Launch the Plugin**: Click the "MPC Downloader" button in the QGIS toolbar
2. **Configure Search Parameters**:
   - Select a STAC collection (e.g., `sentinel-2-l2a`)
   - Define spatial extent using one of three methods:
     - **Bounding Box**: Enter coordinates (min_lon, min_lat, max_lon, max_lat)
     - **QGIS Layer**: Use existing vector layers from your QGIS project
     - **File Import**: Load ROI from GeoJSON, Shapefile, or other vector formats
   - Set date range (ISO 8601 format, e.g., `2023-01-01/2023-12-31`)
   - Optionally set additional filters (cloud cover, etc.)
3. **Search**: Click "Search" to find available items
4. **Select Items**: Choose items from the search results
5. **Configure Download**:
   - Select asset types to download (e.g., specific bands)
   - Choose output directory
   - Set download options (multi-threading, clipping)
6. **Download**: Start the download process with progress tracking
7. **Load to QGIS**: Downloaded data is automatically loaded as layers

### Advanced Options

- **ROI Selection Methods**: Choose between bounding box, QGIS layers, or external files for flexible area definition
- **Layer Integration**: Automatically detect and use vector layers from your QGIS project
- **File Import**: Load complex ROI geometries from GeoJSON, Shapefile, and other supported formats
- **Clipping**: Enable clipping to download only data within your area of interest
- **Multi-threading**: Adjust the number of parallel download threads (default: 4)
- **Preprocessing**: Apply preprocessing steps like reprojection and band stacking
- **Batch Downloads**: Download multiple items simultaneously

## Customization

### Configuration Options

The plugin supports various customization options through the `mpcdl` configuration:

- **Download Threads**: Modify `max_workers` parameter for parallel downloads
- **Output Formats**: Choose between individual band files or stacked multi-band TIFFs
- **Resolution**: Set custom spatial resolution for clipped downloads
- **CRS**: Specify coordinate reference system for output data

### Extending Functionality

The plugin is built on the `mpcdl` package, which can be extended for additional features:

- Add new STAC collections
- Implement custom preprocessing pipelines
- Integrate additional data sources
- Add support for vector data downloads

## Troubleshooting

### Common Issues

#### Plugin Won't Load
- **Cause**: Missing dependencies
- **Solution**: Install required packages via pip (see Installation section)
- **Check**: Verify QGIS Python environment has access to installed packages

#### Search Returns No Results
- **Cause**: Invalid search parameters or no data available for the specified criteria
- **Solution**:
  - Verify collection name (e.g., `sentinel-2-l2a`, `landsat-c2-l2`)
  - Check bounding box coordinates (min_lon, min_lat, max_lon, max_lat)
  - Ensure date range is in ISO 8601 format
  - Try expanding the date range or spatial extent

#### Download Failures
- **Cause**: Network issues, authentication problems, or invalid URLs
- **Solution**:
  - Check internet connection
  - Verify MPC access (may require account setup)
  - Check QGIS log messages for detailed error information
  - Try downloading fewer assets or reducing thread count

#### Layer Won't Load in QGIS
- **Cause**: Corrupted downloads or unsupported format
- **Solution**:
  - Verify downloaded files are valid GeoTIFFs
  - Check file permissions
  - Try manual loading via QGIS "Add Raster Layer" tool
  - Check QGIS log for layer loading errors

### Logging and Debugging

The plugin provides detailed logging through the `mpcdl` package. Check the following for troubleshooting:

- **QGIS Log Messages**: View > Panels > Log Messages
- **Python Console**: Plugins > Python Console (for testing `mpcdl` functions)
- **Console Output**: Check QGIS console for error messages during operation

### Getting Help

- **Documentation**: Refer to the detailed user guide in `help/index.html`
- **Development Guide**: See `DEVELOPMENT_GUIDE.md` for technical details
- **Community Support**: Check QGIS plugin repository or GitHub issues
- **Contact**: mahdi.kalantari555@gmail.com

## License

This plugin is released under the GNU General Public License v2.0. See `LICENSE` file for details.

## Credits

- **Author**: Mahdi Kalantari
- **Email**: mahdi.kalantari555@gmail.com
- **Based on**: QGIS Plugin Builder template
- **Dependencies**: `mpcdl` package for MPC integration

## Version History

- **v1.0**: Initial release with basic search, download, and load functionality
- **v1.1**: Added default collection options (Sentinel-2, Landsat, Sentinel-1) for improved user experience
- **v1.2**: Added flexible ROI selection (bounding box, QGIS layers, file import) and enhanced QGIS integration