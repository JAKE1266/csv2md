"""csv2md —— 零依赖的 CSV → Markdown 表格转换器。

::

    from csv2md import csv_to_markdown

    print(csv_to_markdown("名称,数量\\n键盘,3"))
"""

from csv2md.core.convert import csv_to_markdown

__version__ = "1.0.1"

__all__ = ["csv_to_markdown", "__version__"]
