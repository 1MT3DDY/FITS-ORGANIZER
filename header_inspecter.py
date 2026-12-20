import sys
from pathlib import Path
from astropy.io import fits

for route in sorted(Path(sys.argv[1]).rglob("*.fit*")):
    print("=" * 70)
    print(route.name, f"({route.stat().st_size / 1e6:.1f} MB)")
    with fits.open(route, memmap=True) as h:
        h.info()
        for k in (
            "OBJECT",
            "TELESCOP",
            "INSTRUME",
            "DATE-OBS",
            "RA",
            "DEC",
            "EXPTIME",
            "SNR",
            "HJD",
            "BJD",
        ):
            print(f"  {k:10s} = {h[0].header.get(k, '<does not exist>')}")
