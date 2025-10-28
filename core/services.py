from __future__ import annotations

from decimal import Decimal
from typing import Dict, Iterator, List, Tuple

from django.http import HttpRequest


class Cart:
    """
    Session-backed cart helper.

    Session schema:
    request.session['cart'] = {
        'items': { '<product_id>': { 'qty': int } }
    }
    """

    SESSION_KEY = "cart"

    def __init__(self, request: HttpRequest) -> None:
        self.request = request
        session = request.session
        if self.SESSION_KEY not in session:
            session[self.SESSION_KEY] = {"items": {}}
        self._data: Dict = session[self.SESSION_KEY]

    # Basic structure helpers
    @property
    def items(self) -> Dict[str, Dict[str, int]]:
        return self._data.setdefault("items", {})

    def save(self) -> None:
        self.request.session[self.SESSION_KEY] = self._data
        self.request.session.modified = True

    # Mutations
    def add(self, product_id: int, qty: int = 1, *, replace: bool = False) -> None:
        pid = str(product_id)
        qty = max(1, int(qty))
        if pid not in self.items:
            self.items[pid] = {"qty": qty}
        else:
            self.items[pid]["qty"] = qty if replace else self.items[pid]["qty"] + qty
        self.save()

    def update(self, product_id: int, qty: int) -> None:
        self.add(product_id, qty, replace=True)

    def remove(self, product_id: int) -> None:
        pid = str(product_id)
        if pid in self.items:
            del self.items[pid]
            self.save()

    def clear(self) -> None:
        self._data = {"items": {}}
        self.save()

    # Aggregations (require Product lookup by caller)
    def product_ids(self) -> List[int]:
        return [int(pid) for pid in self.items.keys()]

    def get_qty(self, product_id: int) -> int:
        return int(self.items.get(str(product_id), {}).get("qty", 0))
