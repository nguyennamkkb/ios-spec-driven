# L1 — Quick

For: 1–2 files, obvious approach, no new types. Max 10 lines, output in chat.

## Template

```
Level: L1 — <reason>
Goal: <1 sentence>
Changes:
- `Path/File.swift` → `function()` / `body`: <what changes, 1 line>
Check: <1 line, verifiable>
```

## Example

```
Level: L1 — one view, no new types
Goal: Hide the Buy button when the product is out of stock.
Changes:
- `Views/Product/ProductDetailView.swift` → `body`: show `BuyButton` only when `product.stock > 0`
Check: Product with stock = 0 has no Buy button; stock > 0 still shows it.
```
