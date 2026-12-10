"""Compares the decoding speed of pyrxing with the official zxing-cpp bindings.

Two kinds of measurement are reported, each for read_barcode and read_barcodes:

* Decode: a grayscale image already in memory, so that neither the PNG loading
  nor the color conversion is timed.
* End to end: from a file name to the result, loading and conversion included.

The contenders run interleaved in a random order, so that a change in the machine
load or temperature affects all of them alike.
"""

import gc
import random
import statistics
import time
from collections.abc import Callable
from pathlib import Path
from typing import Any, NamedTuple

import pyrxing
import zxingcpp
from PIL import Image

ASSETS = Path(__file__).with_name("assets")
FUNCTIONS = ["read_barcode", "read_barcodes"]
WARMUP = 20
RUNS = 200


class Case(NamedTuple):
    label: str
    file: str
    format: str
    text: str

    @property
    def path(self) -> str:
        return str(ASSETS / self.file)


CASES = [
    Case("Aztec", "test_aztec.png", "Aztec", "Aztec_31802"),
    Case("Codabar", "test_codabar.png", "Codabar", "A-12656-D"),
    Case("Code 128", "test_code128.png", "Code128", "Python Barcode Random World"),
    Case("Code 39", "test_code39.png", "Code39", "QD9MZ5O"),
    Case("Code 93", "test_code93.png", "Code93", "ABC-1234-/+"),
    Case("DataBar", "test_data_bar.png", "DataBarOmni", "(01)01234567890128"),
    Case(
        "DataBar Exp.",
        "test_data_bar_expanded.png",
        "DataBarExpanded",
        "011234567890123-ABCabc",
    ),
    Case(
        "DataBar Ltd.",
        "test_data_bar_limited.png",
        "DataBarLimited",
        "(01)01234567890128",
    ),
    Case("Data Matrix", "test_data_matrix.png", "DataMatrix", "DataMatrix_31802"),
    Case("DX Film Edge", "test_dx_film_edge.png", "DXFilmEdge", "79-1/11A"),
    Case("EAN-13", "test_ean13.png", "EAN13", "2708639496369"),
    Case("EAN-8", "test_ean8.png", "EAN8", "07727931"),
    Case("ITF", "test_itf.png", "ITF", "4577279804"),
    Case("MaxiCode", "test_maxi_code.png", "MaxiCode", "MaxiCode_46753"),
    Case("Micro QR", "test_micro_qr.png", "MicroQRCode", "0ZFXY9"),
    Case("PDF417", "test_pdf417.png", "PDF417", "PDF417_12417"),
    Case("QR Code", "test_qr_code.png", "QRCode", "https://demo.net/demo/7809"),
    Case("rMQR", "test_rmqr.png", "RMQRCode", "rMQR_31802"),
    # Both libraries report a UPC-A symbol as the EAN-13 it is a subset of.
    Case("UPC-A", "test_upc_a.png", "EAN13", "0041935974561"),
    Case("UPC-E", "test_upc_e.png", "UPCE", "0182749000074"),
]


def normalize(format_name: object) -> str:
    """Drops what differs between the libraries, e.g. "EAN-13" and "EAN13"."""
    return str(format_name).replace(" ", "").replace("-", "").lower()


def verify(case: Case, name: str, result: Any) -> None:
    """Rejects a contender that does not read exactly the expected barcode."""
    results = result if isinstance(result, list) else [result]
    actual = [r and (normalize(r.format), r.text) for r in results]
    expected = [(normalize(case.format), case.text)]
    if actual != expected:
        raise RuntimeError(f"{case.file}: {name} read {actual}, expected {expected}")


def measure(case: Case, contenders: dict[str, Callable[[], Any]]) -> dict[str, float]:
    """Returns the median time of each contender in microseconds."""
    for name, func in contenders.items():
        verify(case, name, func())

    elapsed: dict[str, list[int]] = {name: [] for name in contenders}
    order = list(contenders.items())
    gc.collect()
    gc.disable()
    try:
        for i in range(WARMUP + RUNS):
            random.shuffle(order)
            for name, func in order:
                begin = time.perf_counter_ns()
                result = func()
                end = time.perf_counter_ns()
                del result
                if i >= WARMUP:
                    elapsed[name].append(end - begin)
    finally:
        gc.enable()
    return {name: statistics.median(v) / 1000 for name, v in elapsed.items()}


def decode_contenders(case: Case, function: str) -> dict[str, Callable[[], Any]]:
    with Image.open(case.path) as source:
        image = source.convert("L")
    ours, theirs = getattr(pyrxing, function), getattr(zxingcpp, function)
    return {
        "pyrxing": lambda: ours(image),
        "zxing-cpp": lambda: theirs(image),
    }


def end_to_end_contenders(case: Case, function: str) -> dict[str, Callable[[], Any]]:
    path = case.path
    ours, theirs = getattr(pyrxing, function), getattr(zxingcpp, function)

    def with_pillow(func: Callable[[Any], Any]) -> Any:
        with Image.open(path) as image:
            return func(image)

    return {
        "pyrxing (path)": lambda: ours(path),
        "pyrxing (Pillow)": lambda: with_pillow(ours),
        "zxing-cpp (Pillow)": lambda: with_pillow(theirs),
    }


def difference(ours: float, theirs: float) -> str:
    percent = (1 - ours / theirs) * 100
    return f"{abs(percent):.1f}% {'faster' if percent >= 0 else 'slower'}"


def report(
    title: str, contenders_of: Callable[[Case, str], dict[str, Callable[[], Any]]]
) -> None:
    """Prints a Markdown table whose last contender is the baseline."""
    for function in FUNCTIONS:
        rows = [(c.label, measure(c, contenders_of(c, function))) for c in CASES]
        rows.sort(key=lambda row: next(iter(row[1].values())))

        *ours, baseline = rows[0][1]
        header = ["Format", *ours, baseline, *(f"{name} vs {baseline}" for name in ours)]
        print(f"\n### {title}: `{function}()` (μs, median of {RUNS} runs)\n")
        print(f"| {' | '.join(header)} |")
        print("|---" + "|--:" * (len(header) - 1) + "|")
        for label, times in rows:
            cells = [f"{t:.1f}" for t in times.values()]
            cells += [difference(times[name], times[baseline]) for name in ours]
            print(f"| {' | '.join([label, *cells])} |", flush=True)


def main() -> None:
    report("Decode", decode_contenders)
    report("End to end", end_to_end_contenders)


if __name__ == "__main__":
    main()
