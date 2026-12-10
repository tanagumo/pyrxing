# pyrxing

**pyrxing** is a fast, dependency-free Python barcode/QR code reader for image paths, Pillow images, and NumPy/OpenCV arrays. It is built using [zxing-cpp](https://github.com/zxing-cpp/zxing-cpp) Rust bindings via [PyO3](https://github.com/PyO3/pyo3).

This library offers efficient barcode scanning in pure Python environments, with pre-built native wheels — including full support for **Alpine Linux** and `musl`-based systems where the official [zxing-cpp Python package](https://pypi.org/project/zxing-cpp/) requires additional build steps.

---

## 🚀 Features

* ⚡ **High performance**: Powered by the zxing-cpp 3.2.2 C++ library through optimized Rust bindings with excellent barcode detection performance
* 🐍 **Python-native API**: Simple interface with just two functions: `read_barcode` and `read_barcodes`
* 🔢 **NumPy and OpenCV support**: Decode `uint8` image arrays directly, including non-contiguous views
* 📦 **No system dependencies**: No need for zbar, JRE, or any external libraries
* 🏗 **Alpine Linux compatible**: Pre-built `musllinux` wheels available (no build required)
* 🧠 **Type hinting & autocompletion**: Includes `.pyi` stub files with 35 barcode format variants
* 🔒 **Safe and minimal**: No unnecessary features — just barcode reading
* ⚡ **Competitive performance**: Matches or exceeds official zxing-cpp Python bindings across all formats

---

## ✅ Supported Environments

### Platforms

* **Linux** (manylinux & musllinux wheels)
  * Architectures: `x86_64`, `aarch64`
* **macOS**
  * Universal binaries for both Intel and Apple Silicon (arm64)
* **Windows**
  * Architectures: `x64`

### Python Versions

Python 3.12 - 3.15

---

## 📦 Installation

Install with pip:

```bash
pip install pyrxing
```

**Recommended for Alpine Linux/musl environments**: While the official zxing-cpp Python package requires building from source on musl-based systems, pyrxing provides pre-built wheels for immediate installation.

---

## 📊 Performance

pyrxing is compared with the official zxing-cpp Python bindings on 20 barcode images. Both bundle the same zxing-cpp 3.2.2 C++ core.

**Performance Summary:**
- **Decode** (grayscale image already in memory): `read_barcode()` is about 5–16% faster than zxing-cpp, and `read_barcodes()` ranges from on par to 8% faster
- **End to end with Pillow** (both load the file through Pillow): 2–22% faster for `read_barcode()`, 1–12% for `read_barcodes()`
- **End to end from a path** (pyrxing loads the file itself, zxing-cpp through Pillow): 17–58% faster for `read_barcode()`, 4–24% for `read_barcodes()`

Differences of a few percent are within the run-to-run variation, which reached about 3 percentage points.

### Benchmark Results (μs per call)

"Decode" excludes image loading and color conversion. "End to end" measures from a file name to the result, so it also reflects how fast the image is loaded and converted.

#### Decode: `read_barcode()`

| Format | pyrxing | zxing-cpp | Difference |
|---|--:|--:|--:|
| Data Matrix | 17.7 | 20.5 | **13.6% faster** |
| DX Film Edge | 34.7 | 38.0 | **8.7% faster** |
| Micro QR | 39.0 | 41.1 | **5.2% faster** |
| Aztec | 39.2 | 43.0 | **8.8% faster** |
| rMQR | 43.1 | 45.6 | **5.5% faster** |
| QR Code | 47.8 | 53.2 | **10.3% faster** |
| DataBar | 80.8 | 93.2 | **13.3% faster** |
| DataBar Ltd. | 83.0 | 96.5 | **13.9% faster** |
| PDF417 | 112.8 | 126.4 | **10.8% faster** |
| Code 93 | 125.5 | 146.6 | **14.4% faster** |
| ITF | 132.1 | 149.7 | **11.8% faster** |
| Codabar | 164.5 | 187.5 | **12.2% faster** |
| UPC-E | 177.6 | 198.4 | **10.5% faster** |
| DataBar Exp. | 192.2 | 224.2 | **14.3% faster** |
| MaxiCode | 254.7 | 268.2 | **5.0% faster** |
| EAN-8 | 273.8 | 311.3 | **12.0% faster** |
| EAN-13 | 375.3 | 426.3 | **12.0% faster** |
| UPC-A | 382.1 | 430.1 | **11.2% faster** |
| Code 39 | 392.5 | 468.0 | **16.1% faster** |
| Code 128 | 823.3 | 969.8 | **15.1% faster** |

#### Decode: `read_barcodes()`

| Format | pyrxing | zxing-cpp | Difference |
|---|--:|--:|--:|
| DX Film Edge | 132.6 | 135.0 | **1.8% faster** |
| Micro QR | 172.3 | 175.1 | **1.6% faster** |
| Aztec | 180.2 | 188.1 | **4.2% faster** |
| Data Matrix | 271.0 | 272.1 | **0.4% faster** |
| DataBar | 274.8 | 292.4 | **6.0% faster** |
| rMQR | 277.0 | 284.7 | **2.7% faster** |
| DataBar Ltd. | 281.1 | 299.4 | **6.1% faster** |
| PDF417 | 325.6 | 335.8 | **3.0% faster** |
| Code 93 | 416.5 | 452.2 | **7.9% faster** |
| ITF | 423.2 | 449.5 | **5.8% faster** |
| Codabar | 519.8 | 564.7 | **8.0% faster** |
| DataBar Exp. | 639.1 | 686.2 | **6.9% faster** |
| QR Code | 657.4 | 677.0 | **2.9% faster** |
| UPC-E | 658.7 | 692.1 | **4.8% faster** |
| MaxiCode | 797.1 | 813.6 | **2.0% faster** |
| EAN-8 | 852.0 | 892.3 | **4.5% faster** |
| Code 39 | 1139.0 | 1237.4 | **8.0% faster** |
| UPC-A | 1543.1 | 1609.0 | **4.1% faster** |
| EAN-13 | 1568.6 | 1629.4 | **3.7% faster** |
| Code 128 | 3032.6 | 3232.6 | **6.2% faster** |

#### End to end: `read_barcode()`

| Format | pyrxing (path) | pyrxing (Pillow) | zxing-cpp (Pillow) | Difference (path) | Difference (Pillow) |
|---|--:|--:|--:|--:|--:|
| Micro QR | 54.0 | 66.3 | 68.8 | **21.4% faster** | **3.5% faster** |
| DX Film Edge | 57.1 | 81.2 | 90.2 | **36.7% faster** | **9.9% faster** |
| Aztec | 57.2 | 70.3 | 75.6 | **24.3% faster** | **7.0% faster** |
| rMQR | 65.8 | 77.8 | 79.4 | **17.2% faster** | **2.1% faster** |
| Data Matrix | 69.9 | 130.5 | 166.9 | **58.1% faster** | **21.8% faster** |
| QR Code | 99.5 | 114.7 | 121.0 | **17.8% faster** | **5.3% faster** |
| DataBar Ltd. | 107.8 | 131.9 | 144.9 | **25.6% faster** | **8.9% faster** |
| DataBar | 108.5 | 133.0 | 146.0 | **25.7% faster** | **8.9% faster** |
| Code 93 | 157.6 | 180.0 | 203.2 | **22.5% faster** | **11.4% faster** |
| PDF417 | 162.3 | 199.8 | 226.1 | **28.2% faster** | **11.7% faster** |
| ITF | 162.9 | 216.2 | 261.1 | **37.6% faster** | **17.2% faster** |
| Codabar | 209.4 | 260.5 | 308.8 | **32.2% faster** | **15.6% faster** |
| DataBar Exp. | 226.1 | 249.0 | 280.4 | **19.3% faster** | **11.2% faster** |
| UPC-E | 226.3 | 321.0 | 394.7 | **42.7% faster** | **18.7% faster** |
| EAN-8 | 355.9 | 492.6 | 614.6 | **42.1% faster** | **19.8% faster** |
| MaxiCode | 389.0 | 445.8 | 541.0 | **28.1% faster** | **17.6% faster** |
| EAN-13 | 466.9 | 629.9 | 783.4 | **40.4% faster** | **19.6% faster** |
| Code 39 | 467.9 | 601.0 | 752.9 | **37.9% faster** | **20.2% faster** |
| UPC-A | 476.5 | 643.2 | 794.3 | **40.0% faster** | **19.0% faster** |
| Code 128 | 963.9 | 1228.6 | 1537.5 | **37.3% faster** | **20.1% faster** |

#### End to end: `read_barcodes()`

| Format | pyrxing (path) | pyrxing (Pillow) | zxing-cpp (Pillow) | Difference (path) | Difference (Pillow) |
|---|--:|--:|--:|--:|--:|
| DX Film Edge | 154.7 | 180.2 | 189.1 | **18.2% faster** | **4.7% faster** |
| Micro QR | 185.8 | 199.5 | 204.9 | **9.3% faster** | **2.6% faster** |
| Aztec | 200.6 | 215.2 | 223.5 | **10.2% faster** | **3.7% faster** |
| rMQR | 299.8 | 314.1 | 322.1 | **6.9% faster** | **2.5% faster** |
| DataBar | 304.1 | 329.4 | 348.1 | **12.7% faster** | **5.4% faster** |
| DataBar Ltd. | 307.3 | 332.7 | 352.0 | **12.7% faster** | **5.5% faster** |
| Data Matrix | 320.9 | 383.8 | 422.2 | **24.0% faster** | **9.1% faster** |
| PDF417 | 374.2 | 414.0 | 441.9 | **15.3% faster** | **6.3% faster** |
| Code 93 | 450.6 | 475.6 | 512.2 | **12.0% faster** | **7.2% faster** |
| ITF | 454.2 | 509.1 | 565.2 | **19.6% faster** | **9.9% faster** |
| Codabar | 569.6 | 621.9 | 690.6 | **17.5% faster** | **10.0% faster** |
| DataBar Exp. | 673.9 | 699.3 | 749.1 | **10.0% faster** | **6.7% faster** |
| QR Code | 708.8 | 724.8 | 752.4 | **5.8% faster** | **3.7% faster** |
| UPC-E | 710.4 | 805.6 | 896.1 | **20.7% faster** | **10.1% faster** |
| EAN-8 | 929.3 | 1067.4 | 1199.1 | **22.5% faster** | **11.0% faster** |
| MaxiCode | 951.7 | 1026.3 | 1160.7 | **18.0% faster** | **11.6% faster** |
| Code 39 | 1213.8 | 1351.9 | 1534.5 | **20.9% faster** | **11.9% faster** |
| UPC-A | 1638.6 | 1814.1 | 1990.9 | **17.7% faster** | **8.9% faster** |
| EAN-13 | 1660.9 | 1824.9 | 2000.1 | **17.0% faster** | **8.8% faster** |
| Code 128 | 3169.9 | 3437.7 | 3858.4 | **17.8% faster** | **10.9% faster** |

### Benchmark Environment

- **OS**: macOS 27.2.1 (Apple Silicon)
- **CPU**: Apple M5 Max
- **Python**: 3.15.2
- **Libraries**: pyrxing 0.9.0 (zxing-cpp crate 0.5.6), zxing-cpp 3.2.2, Pillow 13.0.0
- **Method**: Median of 200 runs after a 20-run warm-up, with the libraries interleaved in a random order. Every result is checked against the expected barcode first

**Test Images**: Located in [`assets/`](assets/) directory:
- 1D Barcodes: `test_codabar.png`, `test_code39.png`, `test_code93.png`, `test_code128.png`, `test_ean8.png`, `test_ean13.png`, `test_itf.png`, `test_upc_a.png`, `test_upc_e.png`, `test_data_bar.png`, `test_data_bar_expanded.png`, `test_data_bar_limited.png`
- 2D Barcodes: `test_qr_code.png`, `test_micro_qr.png`, `test_rmqr.png`, `test_aztec.png`, `test_data_matrix.png`, `test_pdf417.png`, `test_maxi_code.png`
- Specialty: `test_dx_film_edge.png`

**Reproduce benchmarks**: See [`benchmark.py`](benchmark.py) for the complete benchmark script.

---

## 🧪 Usage

```python
from pyrxing import read_barcode, read_barcodes

# Read a single barcode from an image path
barcode = read_barcode("example.png")

# Read multiple barcodes from an image
barcodes = read_barcodes("example.png")

# Optionally filter by barcode format
barcodes = read_barcodes("example.png", formats=['QRCode'])
```

You can also pass an object that conforms to the `ImageProtocol` instead of a path.
```python
from pyrxing import read_barcode
from PIL import Image

# Read a single barcode from PIL.Image.Image object
barcode = read_barcode(Image.open("example.png"))
```

NumPy-compatible `uint8` arrays are accepted in grayscale (`H, W`) and single-channel (`H, W, 1`) shapes. Sliced and other non-contiguous arrays are supported.

This example generates a QR code with optional OpenCV, then passes the resulting NumPy array directly to the built pyrxing library:

```python
import cv2

from pyrxing import read_barcode

payload = "Hello from OpenCV"
qr_code = cv2.QRCodeEncoder_create().encode(payload)
qr_code = cv2.copyMakeBorder(
  qr_code, 4, 4, 4, 4, cv2.BORDER_CONSTANT, value=255
)
qr_code = cv2.resize(
  qr_code, None, fx=8, fy=8, interpolation=cv2.INTER_NEAREST
)
qr_code = cv2.cvtColor(qr_code, cv2.COLOR_BGR2GRAY)

barcode = read_barcode(qr_code, formats=["QRCode"])
assert barcode is not None
assert barcode.text == payload
```

NumPy and OpenCV are integrations, not runtime dependencies of pyrxing. Install them separately when needed.

---

## 🚫 Not Planned

* ❌ Barcode generation

---

## 📚 API Reference

For full API and type hints, see `pyrxing.pyi` or use your IDE's autocomplete.

```python
import os
from typing import Any, Literal, Protocol

BarcodeFormat = Literal[
    "Aztec",
    "AztecCode",
    "AztecRune",
    "Codabar",
    "Code39",
    "Code93",
    "Code128",
    "CompactPDF417",
    "DataBar",
    "DataBarExpanded",
    "DataBarExpandedStacked",
    "DataBarLimited",
    "DataBarOmni",
    "DataBarStacked",
    "DataBarStackedOmni",
    "DataMatrix",
    "DXFilmEdge",
    "EAN2",
    "EAN5",
    "EAN8",
    "EAN13",
    "EANUPC",
    "ISBN",
    "ITF",
    "MaxiCode",
    "MicroPDF417",
    "MicroQRCode",
    "PDF417",
    "PZN",
    "QRCode",
    "QRCodeModel1",
    "QRCodeModel2",
    "RMQRCode",
    "UPCA",
    "UPCE",
]


class ImageProtocol(Protocol):
    @property
    def mode(self) -> str: ...

    @property
    def width(self) -> int: ...

    @property
    def height(self) -> int: ...

    def tobytes(self) -> bytes:
        """return pixel data as byte array"""

    def convert(self, mode: str) -> Any: ...

    def load(self): ...


class ArrayProtocol(Protocol):
    @property
    def __array_interface__(self) -> dict[str, Any]: ...

    def tobytes(self) -> bytes: ...


class Error(Exception):
    """Base class of every exception the module raises."""


class BarcodeDecodeError(Error):
    """The reader backend failed to decode the image."""


class ImageError(Error):
    """The image cannot be used: unreadable, of an unsupported mode, or malformed."""


class UnsupportedFormatError(Error):
    """A requested barcode format name is not supported."""

    @property
    def format(self) -> str:
        """The rejected barcode format name."""


class Point:
    @property
    def x(self) -> int: ...

    @property
    def y(self) -> int: ...

class DecodeResult:
    @property
    def text(self) -> str: ...

    @property
    def points(self) -> list[Point]: ...

    @property
    def format(self) -> str: ...


def read_barcode(image: str | os.PathLike[str] | ImageProtocol | ArrayProtocol, *, formats: list[BarcodeFormat] | None = None) -> DecodeResult | None: ...
def read_barcodes(image: str | os.PathLike[str] | ImageProtocol | ArrayProtocol, *, formats: list[BarcodeFormat] | None = None) -> list[DecodeResult]: ...
```

---

## License

Apache License 2.0
