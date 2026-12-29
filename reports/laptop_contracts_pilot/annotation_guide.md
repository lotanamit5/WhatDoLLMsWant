# Annotation guide

One row = one condition. The request is in the first row of its block; the other rows of the block are empty slots.
Need more slots: insert a row. A request with no condition: leave its block empty.
The model gets the same rules, so please note any rule you disagree with.

| column | what to write |
|---|---|
| `feature` | brand, screen_size, ram, storage, cpu, price, os, battery, weight, gpu, use_case, other |
| `operator` | `at least`, `at most`, `range`, `not`. **Empty means `=`** (Excel takes a typed `=` for a formula) |
| `value` | the value as stated: 16GB, 15 inch, i5 or i7, big, gaming |
| `level` | only for brand, screen_size, ram, storage, cpu, and only if explicit: the level from the list below, or `off-grid`. More than one: `8GB \| 16GB` |
| `strength` | empty means `must`; `prefer` when the text softens it ("ideally", "would be nice", "if possible") |
| `type` | empty means `explicit` (a number, a name, a class: 16GB, Dell, SSD, i7); `vague` for ("big screen", "lots of memory", "fast processor") |
| `evidence` | the words of the request, copied. Optional: it helps when we look at a disagreement |

## Levels of `real_laptops`

| feature | levels |
|---|---|
| brand | Acer, Asus, Dell, HP, Lenovo, MSI |
| screen_size | 10.1-inch, 12.5-inch, 13.3-inch, 14-inch, 15.6-inch, 17.3-inch, 18.4-inch |
| ram | 2GB, 4GB, 8GB, 12GB, 16GB, 32GB |
| storage | 32GB Flash Storage, 64GB Flash Storage, 128GB SSD, 180GB SSD, 256GB SSD, 500GB HDD, 512GB SSD, 1TB HDD, 1TB Hybrid, 1TB SSD, 128GB SSD + 1TB HDD, 256GB SSD + 1TB Hybrid, 512GB SSD + 1TB HDD |
| cpu | Core i3, Core i5, Core i7, Core M, Celeron, Pentium, Atom |

## Rules

1. Only what the text says. "For gaming" is a use case, not a GPU or RAM condition.
2. No rounding: "500GB SSD" is `off-grid`, Apple is `off-grid`. One exception (Lotan, 2026-12-29): 13, 15 and 17 inch are the levels 13.3, 15.6 and 17.3. For a screen size just fill `value`; the script finds the level, also in rows filled before this decision.
3. "At least 16GB" is level 16GB with operator `at least`.
4. A range gets the levels inside it: "13 to 15 inch" is `13.3-inch | 14-inch | 15.6-inch`.
5. A partly stated value gets every level it fits. "SSD" fits every single SSD; you can write `SSD` in `level` and "1TB" as `1TB`: the script fills in the list. The same for `Intel`.
6. "Dell or HP" is one condition with two levels. "At least 8GB, ideally 16GB" is two conditions.
7. A product line names its brand: MacBook and "a Mac" are Apple, ThinkPad is Lenovo. Do not derive an OS from it.
8. "Memory" with a small size or no size is ram. "Hard drive", "disk", "space" are storage.
9. CPU speed ("2.5 GHz") or cores ("quad core") are explicit and `off-grid`.
10. Each separate use is its own use_case. Speed of the whole laptop, design, keyboard, ports, resolution, touchscreen are `other`.
