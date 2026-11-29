"""支持 ``python -m csv2md`` 直接运行。"""

import sys

from csv2md.cli import main

if __name__ == "__main__":
    sys.exit(main())
