from __future__ import annotations

from decimal import Decimal
from typing import Dict

from .services import Cart
from .models import Product


def cart(request) -> Dict[str, object]:
    """Expose cart_count and cart_total globally to templates."""
    try:
        cart = Cart(request)
        count = 0
        total = Decimal("0.00")
        pmap = {p.id: p for p in Product.objects.filter(id__in=cart.product_ids()).only("id", "price")}
        for pid in cart.product_ids():
            qty = cart.get_qty(pid)
            count += qty
            price = getattr(pmap.get(pid), "price", Decimal("0.00")) or Decimal("0.00")
            total += price * qty
        return {"cart_count": count, "cart_total": total}
    except Exception:
        # Fail-safe: never break templates due to cart context
        return {"cart_count": 0, "cart_total": Decimal("0.00")}
