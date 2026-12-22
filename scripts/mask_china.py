#!/usr/bin/env python3
"""Mask a GeoTIFF with the China exclusion GeoJSON (requires rasterio).

Usage:
  python3 scripts/mask_china.py --input in.tif --mask metadata/china_exclusion_mask.geojson \
      --output out.tif --nodata -9999

The input raster CRS may be any CRS supported by rasterio; the mask is
reprojected to the raster CRS on the fly. No boundary geometry is modified.
"""
import argparse
import json
from pathlib import Path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--mask", required=True)
    ap.add_argument("--output", required=True)
    ap.add_argument("--nodata", type=float, default=-9999.0)
    ap.add_argument("--all-touched", action="store_true")
    args = ap.parse_args()

    import rasterio
    from rasterio.features import geometry_mask
    from rasterio.warp import transform_geom
    import numpy as np

    geojson = json.loads(Path(args.mask).read_text(encoding="utf-8"))
    geoms = [f["geometry"] for f in geojson["features"]]
    with rasterio.open(args.input) as src:
        mask = geometry_mask(
            [transform_geom(src.crs, "EPSG:4326", g) for g in geoms],
            out_shape=(src.height, src.width),
            transform=src.transform,
            invert=True,
            all_touched=args.all_touched,
        )
        profile = src.profile.copy()
        profile.update(nodata=args.nodata, compress="deflate", tiled=True, blockxsize=512, blockysize=512)
        if profile.get("dtype", "float32").startswith("uint"):
            profile["dtype"] = "float32"
        with rasterio.open(args.output, "w", **profile) as dst:
            for b in range(1, src.count + 1):
                arr = src.read(b).astype("float32")
                arr[mask] = args.nodata
                dst.write(arr, b)
    print(json.dumps({"output": args.output, "masked_pixels": int(mask.sum())}))


if __name__ == "__main__":
    main()
