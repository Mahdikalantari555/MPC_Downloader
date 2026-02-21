# MPC Downloader Plugin Documentation

## Table of Contents

1. [Overview](#overview)
2. [Features](#features)
3. [Installation](#installation)
4. [Usage](#usage)
5. [Development History](#development-history)
6. [Technical Details](#technical-details)
7. [Recent Changes](#recent-changes)
8. [Troubleshooting](#troubleshooting)
9. [Contributing](#contributing)
10. [License and Credits](#license-and-credits)

## 1. Overview

The MPC Downloader is a QGIS plugin that provides a user-friendly interface for downloading and loading remote sensing data from Microsoft Planetary Computer (MPC) directly into QGIS. The plugin leverages the `mpcdl` Python package to provide seamless access to STAC (SpatioTemporal Asset Catalog) collections, enabling researchers, analysts, and GIS professionals to easily access satellite imagery and geospatial data.

### Purpose and Target Audience

This plugin is designed for:
- Remote sensing researchers and analysts
- GIS professionals working with satellite data
- Environmental scientists and urban planners
- Anyone needing access to planetary-scale geospatial datasets

The plugin bridges the gap between complex STAC APIs and user-friendly GIS workflows, making planetary computer data accessible to non-technical users while providing advanced features for experienced analysts.

### Key Capabilities

- **STAC Collection Access**: Direct access to Microsoft Planetary Computer STAC collections
- **Spatial and Temporal Filtering**: Flexible region of interest (ROI) selection and date range filtering
- **Multi-threaded Downloads**: Efficient parallel downloading with progress tracking
- **QGIS Integration**: Automatic loading of downloaded data as QGIS layers
- **Preprocessing Support**: Clipping, reprojection, and format conversion
- **Batch Processing**: Download multiple scenes simultaneously

## 2. Features

### Core Features

- **🔍 STAC Collection Search**: Search Microsoft Planetary Computer STAC collections (Sentinel-2, Landsat, Sentinel-1) by spatial extent, date range, and cloud cover
- **⚡ Multi-threaded Downloads**: Efficient parallel downloading of multiple assets with configurable thread count and progress tracking
- **🛡️ Robust Error Handling**: Comprehensive error handling with detailed logging and user feedback
- **🗺️ QGIS Integration**: Automatic loading of downloaded raster data as QGIS layers with proper CRS handling
- **📊 Progress Tracking**: Real-time progress bars and status updates during search and download operations

### Advanced Features

- **Flexible ROI Selection**: Multiple methods for defining regions of interest:
  - Bounding box coordinates
  - QGIS vector layers
  - Current map extent
  - External vector files (GeoJSON, Shapefile)
- **Band Selection**: Interactive band selection dialog with detailed band information
- **Clipping Support**: Download and clip data to specific bounding boxes
- **Preprocessing**: Optional preprocessing including reprojection and resampling
- **Batch Downloads**: Download multiple STAC items simultaneously
- **Sorting and Filtering**: Sort search results by date or cloud cover

### User Interface Features

- **Real-time Validation**: Dynamic form validation with visual feedback
- **Asynchronous Operations**: Non-blocking search and download operations
- **Detailed Logging**: Comprehensive logging to QGIS message panel
- **Cancel Operations**: Ability to cancel running operations
- **Progress Visualization**: Progress bars and status messages

## 3. Installation

### Prerequisites

- **QGIS**: Version 3.28 or later
- **Python**: Version 3.8 or later (included with QGIS)
- **Internet Connection**: Required for accessing Microsoft Planetary Computer

### Python Dependencies

The plugin requires the following Python packages (automatically installed via requirements.txt):

```txt
numpy==1.26.4
rioxarray==0.19.0
rasterio==1.4.3
geopandas==1.1.1
xarray==2025.10.1
stackstac==0.5.1
pystac-client==0.9.0
planetary-computer==1.0.0
pystac==1.10.0
shapely==2.1.2
pyproj==3.7.2
requests
tqdm
python-dotenv==1.1.1
```

### Installing Dependencies

Before installing the plugin, ensure the required Python packages are installed:

```bash
# Install dependencies
pip install -r mpc_downlaoder/requirements.txt

# Or install manually with pinned versions
pip install numpy==1.26.4 rioxarray==0.19.0 rasterio==1.4.3 geopandas==1.1.1 xarray==2025.10.1 stackstac==0.5.1 pystac-client==0.9.0 planetary-computer==1.0.0 pystac==1.10.0 shapely==2.1.2 pyproj==3.7.2 requests tqdm python-dotenv==1.1.1
```

### Plugin Installation

1. **Download**: Obtain the plugin files from the repository
2. **Locate Plugin Directory**: Copy the `mpc_downlaoder` folder to your QGIS plugins directory:
   - **Windows**: `C:\Users\<username>\AppData\Roaming\QGIS\QGIS3\profiles\default\python\plugins`
   - **Linux**: `~/.local/share/QGIS/QGIS3/profiles/default/python/plugins`
   - **macOS**: `~/Library/Application Support/QGIS/QGIS3/profiles/default/python/plugins`
3. **Restart QGIS**: Close and reopen QGIS
4. **Enable Plugin**: Go to `Plugins > Manage and Install Plugins`, find "MPC Downloader" and check the box
5. **Access Plugin**: The "MPC Downloader" button will appear in the QGIS toolbar

### Post-Installation Configuration

The plugin is ready to use immediately after installation. Default settings include:
- Sentinel-2 L2A as the default collection
- Tehran, Iran area as default bounding box
- 2025 as default date range
- 20% maximum cloud cover
- 4 parallel download threads

## 4. Usage

### Basic Workflow

1. **Launch Plugin**: Click the "MPC Downloader" button in the QGIS toolbar
2. **Configure Search Parameters**:
   - Select STAC collection (Sentinel-2, Landsat, etc.)
   - Define spatial extent using one of four methods
   - Set date range (ISO 8601 format)
   - Configure cloud cover limit
3. **Search**: Click "Search" to find available items
4. **Select Items**: Choose items from search results
5. **Configure Download**:
   - Select bands/assets to download
   - Choose output directory
   - Set download options
6. **Download**: Start the download process
7. **Load to QGIS**: Downloaded data is automatically loaded as layers

### Advanced Usage

#### ROI Selection Methods

**Bounding Box**: Enter coordinates manually (min_lon, min_lat, max_lon, max_lat)

**QGIS Layer**: Use existing vector layers from your QGIS project

**Map Extent**: Use the current QGIS map canvas extent

**File Import**: Load ROI from GeoJSON, Shapefile, or other supported vector formats

#### Band Selection

- Click "Select Bands..." to open the band selection dialog
- View detailed band information (name, description, wavelength, resolution)
- Select individual bands or use recommended presets
- Bands are displayed with checkboxes for easy selection

#### Download Configuration

- **Output Directory**: Specify where downloaded files will be saved
- **Clipping**: Enable to clip downloads to ROI boundaries
- **Threading**: Adjust number of parallel download threads (default: 4)
- **Overwrite**: Choose whether to overwrite existing files

### Configuration Options

The plugin supports various customization options:

- **Default Collections**: Pre-configured STAC collections
- **Date Ranges**: Flexible temporal filtering
- **Cloud Cover**: Maximum cloud cover percentage
- **Output Formats**: GeoTIFF and other raster formats
- **CRS Settings**: Coordinate reference system handling

### Best Practices

- **Start Broad**: Begin with wide search parameters and narrow down
- **Monitor Resources**: Large downloads may require significant disk space and bandwidth
- **Use Clipping**: Enable clipping for large areas to reduce download size
- **Check Logs**: Monitor QGIS message panel for detailed operation status
- **Cancel if Needed**: Use cancel button for long-running operations

## 5. Development History

### Version Timeline

- **v1.0 (Initial Release)**: Basic search, download, and load functionality for Microsoft Planetary Computer data
- **v1.1 (Collection Defaults)**: Added default collection options (Sentinel-2, Landsat, Sentinel-1) for improved user experience
- **v1.2 (ROI Enhancement)**: Implemented flexible ROI selection (bounding box, QGIS layers, file import) and enhanced QGIS integration

### Key Milestones

**Phase 1: Core Functionality (2024)**
- Initial plugin development using QGIS Plugin Builder template
- Integration with `mpcdl` Python package
- Basic STAC search and download capabilities
- QGIS layer loading functionality

**Phase 2: User Experience (2025)**
- Asynchronous operations to prevent UI blocking
- Progress tracking and error handling improvements
- Band selection dialog with detailed band information
- Multiple ROI selection methods

**Phase 3: Performance and Reliability (2025)**
- Multi-threaded download implementation
- Robust error handling and recovery
- Real-time validation and feedback
- Performance optimizations for large datasets

### Current Development Status

The plugin is actively maintained and in production use. Current development focuses on:

- Performance improvements for large-scale downloads
- Additional STAC collection support
- Enhanced preprocessing capabilities
- User interface refinements

### Roadmap

Future enhancements may include:
- Support for additional data sources beyond Microsoft Planetary Computer
- Advanced preprocessing pipelines
- Time series analysis tools
- Integration with QGIS processing framework
- Cloud-based processing options

## 6. Technical Details

### Architecture Overview

The plugin follows a modular architecture with clear separation of concerns:

#### Plugin Structure
```
mpc_downlaoder/
├── __init__.py                 # Plugin initialization
├── mpc_downlaoder.py          # Main plugin class
├── mpc_downlaoder_dialog.py   # Main dialog implementation
├── band_selection_dialog.py   # Band selection dialog
├── resources.py               # Qt resources
├── metadata.txt               # Plugin metadata
├── requirements.txt           # Python dependencies
└── mpcdl/                     # Core functionality package
    ├── __init__.py
    ├── stac.py                # STAC operations
    ├── download.py            # Download functionality
    ├── load.py                # Data loading utilities
    ├── preprocess.py          # Preprocessing functions
    └── utils.py               # Utility functions
```

#### Component Relationships

- **Main Dialog**: User interface and workflow orchestration
- **Worker Threads**: Asynchronous search and download operations
- **Band Selection Dialog**: Interactive band selection interface
- **MPCDL Package**: Core business logic and API integration

### Dependencies & Requirements

#### Python Ecosystem
- **Geospatial Libraries**: `geopandas`, `rasterio`, `rioxarray` for spatial data handling
- **STAC Integration**: `pystac-client`, `planetary-computer` for MPC access
- **Data Processing**: `xarray`, `stackstac` for multi-dimensional arrays
- **UI Framework**: PyQt5 (included with QGIS) for user interface

#### QGIS Integration Points
- **Plugin Framework**: Standard QGIS plugin architecture
- **Layer Management**: `QgsProject` and `QgsMapLayer` for layer handling
- **Coordinate Systems**: Integration with QGIS CRS system
- **Message System**: QGIS logging and user feedback

### STAC Integration

#### Microsoft Planetary Computer API
- **Authentication**: Automatic token management via `planetary-computer` package
- **Collection Access**: Direct access to STAC collections via `pystac-client`
- **Search Parameters**: Spatial, temporal, and attribute-based filtering
- **Asset Management**: Signed URL generation for secure downloads

#### Search Implementation
```python
# Example search workflow
items = search_mpc_collection(
    collection="sentinel-2-l2a",
    bbox=[min_lon, min_lat, max_lon, max_lat],
    datetime_range="2025-01-01/2025-12-31",
    limit=50,
    max_cloud_cover=20
)
```

### Download Mechanism

#### Multi-threading Implementation
- **ThreadPoolExecutor**: Python's concurrent.futures for parallel downloads
- **Worker Threads**: Separate threads for search and download operations
- **Progress Tracking**: `tqdm` integration for progress bars
- **Cancellation Support**: Graceful operation cancellation

#### Download Workflow
1. **Asset Resolution**: Get signed URLs for selected assets
2. **Parallel Downloads**: Distribute downloads across worker threads
3. **Progress Updates**: Real-time progress reporting to UI
4. **Error Handling**: Individual download failure handling
5. **File Management**: Organized output directory structure

### QGIS Integration

#### Layer Loading
- **Raster Layers**: `QgsRasterLayer` for GeoTIFF loading
- **CRS Handling**: Automatic coordinate reference system detection
- **Layer Naming**: Descriptive names based on item IDs and asset keys
- **Project Integration**: Automatic addition to current QGIS project

#### Signal/Slot Connections
- **Real-time Validation**: Form field validation with immediate feedback
- **UI Updates**: Dynamic UI state management based on user input
- **Progress Communication**: Thread-to-UI communication for progress updates

### Data Processing

#### Clipping and Reprojection
- **Spatial Operations**: `geopandas` and `shapely` for geometry operations
- **Reprojection**: `pyproj` for coordinate system transformations
- **Clipping**: `rasterio` mask functionality for spatial clipping
- **Resolution Handling**: Custom resolution settings for output

#### Format Handling
- **Input Formats**: Support for various STAC asset formats
- **Output Formats**: GeoTIFF as primary output format
- **Band Stacking**: Multi-band raster creation
- **Metadata Preservation**: STAC metadata retention in output files

### Performance Considerations

#### Thread Optimization
- **Default Thread Count**: 4 parallel downloads (configurable)
- **System Adaptation**: Automatic adjustment based on system capabilities
- **Memory Management**: Efficient memory usage for large datasets
- **Network Efficiency**: Connection pooling and retry mechanisms

#### Memory Usage
- **Streaming Downloads**: Avoid loading entire files into memory
- **Chunked Processing**: Process large rasters in chunks
- **Temporary Files**: Strategic use of temporary storage
- **Garbage Collection**: Proper cleanup of large objects

## 7. Recent Changes

### Performance Improvements
- **Search Speed Optimization**: Improved query performance and reduced response times
- **Download Efficiency**: Enhanced multi-threading implementation for faster downloads
- **Memory Usage**: Reduced memory footprint for large dataset processing

### UI Enhancements
- **Date Range Handling**: Simplified date input with default 2025 range
- **Band Selection**: Consistent band selection between dialog and text input
- **Validation Feedback**: Real-time form validation with visual indicators
- **Progress Display**: Improved progress tracking and user feedback

### Bug Fixes
- **Download Button Validation**: Fixed type error in UI state management
- **ROI Reprojection**: Corrected coordinate system handling for region of interest
- **Band Selection Consistency**: Synchronized band selection between UI components
- **Error Handling**: Improved error messages and recovery mechanisms

### Configuration Updates
- **Default Settings**: Updated default date range to 2025
- **Collection Options**: Enhanced default collection selections
- **Thread Count**: Optimized default parallel download settings

### Known Issues and Current Focus
- **Large Dataset Handling**: Ongoing optimization for very large downloads
- **Network Reliability**: Improving resilience to network interruptions
- **UI Responsiveness**: Enhancing user experience for long operations

### Future Development Plans
- **Additional Collections**: Support for more STAC collections
- **Advanced Preprocessing**: Enhanced data processing capabilities
- **Batch Processing**: Improved workflow automation
- **Cloud Integration**: Potential cloud-based processing options

## 8. Troubleshooting

### Common Issues

#### Plugin Won't Load
**Symptoms**: Plugin doesn't appear in QGIS plugin manager or fails to load

**Causes**:
- Missing Python dependencies
- Incompatible QGIS version
- Corrupted plugin installation

**Solutions**:
1. Verify QGIS version (3.28+ required)
2. Install dependencies: `pip install -r requirements.txt`
3. Check Python path in QGIS
4. Reinstall plugin files
5. Check QGIS logs for detailed error messages

#### No Search Results
**Symptoms**: Search returns zero items

**Causes**:
- Invalid search parameters
- No data available for specified criteria
- Network connectivity issues
- API access problems

**Solutions**:
1. Verify collection name (e.g., `sentinel-2-l2a`, `landsat-c2-l2`)
2. Check bounding box coordinates (valid longitude/latitude ranges)
3. Ensure date range is in ISO 8601 format
4. Expand search criteria (larger area, longer time range)
5. Check internet connection and MPC access

#### Download Failures
**Symptoms**: Downloads fail or incomplete

**Causes**:
- Network interruptions
- Authentication issues
- Disk space limitations
- Invalid asset URLs

**Solutions**:
1. Check internet connection stability
2. Verify sufficient disk space
3. Reduce thread count for network issues
4. Check QGIS logs for specific error details
5. Try downloading fewer items at once

#### Layer Loading Issues
**Symptoms**: Downloaded data doesn't appear in QGIS

**Causes**:
- Corrupted download files
- Unsupported file formats
- CRS compatibility issues
- QGIS layer loading errors

**Solutions**:
1. Verify downloaded files are valid GeoTIFFs
2. Check file permissions and accessibility
3. Manually add layers via QGIS "Add Layer" menu
4. Check QGIS logs for layer loading errors
5. Verify CRS compatibility

### Error Messages and Solutions

#### "TypeError: setEnabled argument must be bool"
**Cause**: UI validation logic error with incorrect data types

**Solution**: Update plugin to latest version with validation fixes

#### "No module named 'mpcdl'"
**Cause**: Missing or incorrectly installed dependencies

**Solution**: Run `pip install -r requirements.txt` in QGIS Python environment

#### "STAC API timeout"
**Cause**: Network connectivity or API availability issues

**Solution**: Retry operation, check internet connection, try different time

### Debugging Techniques

#### Enable Detailed Logging
1. Open QGIS Python console
2. Check message log panel (View > Panels > Log Messages)
3. Monitor console output during operations

#### Test Individual Components
1. Use QGIS Python console to test `mpcdl` functions directly
2. Verify STAC API access independently
3. Test file system permissions

#### Network Diagnostics
1. Test basic internet connectivity
2. Verify access to planetarycomputer.microsoft.com
3. Check firewall and proxy settings

### Getting Help

#### Documentation Resources
- **Plugin README**: Basic installation and usage
- **QGIS Plugin Repository**: Community support and updates
- **GitHub Issues**: Bug reports and feature requests

#### Support Channels
- **Email**: mahdi.kalantari555@gmail.com
- **GitHub**: Create issues for bugs and feature requests
- **QGIS Forums**: Community discussion and support

#### Diagnostic Information
When reporting issues, include:
- QGIS version and operating system
- Plugin version
- Python version
- Error messages and stack traces
- Steps to reproduce the issue

## 9. Contributing

### Development Environment Setup

1. **Clone Repository**: Get the plugin source code
2. **Install Dependencies**: `pip install -r requirements.txt`
3. **QGIS Development**: Set up QGIS for plugin development
4. **Testing**: Run plugin in development mode

### Code Structure and Organization

#### Main Components
- **Dialog Classes**: User interface implementation
- **Worker Classes**: Asynchronous operation handling
- **Utility Modules**: Helper functions and utilities
- **Resources**: Qt designer files and assets

#### Coding Standards
- **PEP 8**: Python style guide compliance
- **Documentation**: Comprehensive docstrings
- **Error Handling**: Robust exception handling
- **Logging**: Appropriate logging levels

### Testing Guidelines

#### Unit Testing
- Test individual functions and methods
- Mock external API calls
- Test error conditions

#### Integration Testing
- Test full workflow scenarios
- Verify QGIS integration
- Test with different data sources

#### User Acceptance Testing
- Test with real-world use cases
- Verify performance with large datasets
- Test edge cases and error conditions

### Contribution Workflow

1. **Fork Repository**: Create personal fork
2. **Create Branch**: Feature or bug fix branch
3. **Implement Changes**: Follow coding standards
4. **Add Tests**: Include appropriate tests
5. **Submit Pull Request**: With detailed description
6. **Code Review**: Address review feedback

## 10. License and Credits

### License

This plugin is released under the GNU General Public License v2.0. See `LICENSE` file for details.

The GNU GPL v2.0 ensures that:
- The plugin remains free and open source
- Modifications must be shared under the same license
- Users have freedom to run, study, modify, and distribute the software

### Authors and Contributors

**Primary Author**
- **Mahdi Kalantari** - Plugin development and maintenance
- **Email**: mahdi.kalantari555@gmail.com

**Contributors**
- Community contributors via GitHub pull requests
- Beta testers and bug reporters

### Acknowledgments

**Based On**
- QGIS Plugin Builder template
- `mpcdl` Python package for MPC integration

**Dependencies**
- Microsoft Planetary Computer team for data access
- Open source geospatial Python ecosystem
- QGIS development team for plugin framework

**Inspiration**
- Remote sensing and GIS communities
- Open data and reproducible research initiatives

### Version Information

**Current Version**: 1.2
**Release Date**: December 2025
**Compatibility**: QGIS 3.28+

---

*This documentation is maintained as part of the MPC Downloader plugin project. For the latest updates, please check the project repository.*