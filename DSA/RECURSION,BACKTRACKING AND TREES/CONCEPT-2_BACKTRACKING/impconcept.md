# N-Queens Diagonal Formulas (`r + c` & `r - c`)

## 4x4 Chessboard Reference
```text
       Col 0    Col 1    Col 2    Col 3
     +--------+--------+--------+--------+
Row 0| (0,0)\ | (0,1)  | (0,2)  | (0,3)/ |
     +--------+--------+--------+--------+
Row 1| (1,0)  | (1,1)\ | (1,2)/ | (1,3)  |
     +--------+--------+--------+--------+
Row 2| (2,0)  | (2,1)/ | (2,2)\ | (2,3)  |
     +--------+--------+--------+--------+
Row 3| (3,0)/ | (3,1)  | (3,2)  | (3,3)\ |
     +--------+--------+--------+--------+
```

---

## 1. Negative Diagonal (`\`) -> Formula: `r - c`
* **Movement:** 1 step Down (`r + 1`) aur 1 step Right (`c + 1`)
* **Formula Derivation:**
  `(r + 1) - (c + 1)`
  `= r + 1 - c - 1`  *(+1 aur -1 cancel)*
  `= r - c`  **(Hamesha Constant!)**
* **Board Proof (`\` line):**
  * `(0, 0)` -> `0 - 0 = 0`
  * `(1, 1)` -> `1 - 1 = 0`
  * `(2, 2)` -> `2 - 2 = 0`
  * `(3, 3)` -> `3 - 3 = 0`

---

## 2. Positive Diagonal (`/`) -> Formula: `r + c`
* **Movement:** 1 step Up (`r - 1`) aur 1 step Right (`c + 1`)
* **Formula Derivation:**
  `(r - 1) + (c + 1)`
  `= r - 1 + c + 1`  *(-1 aur +1 cancel)*
  `= r + c`  **(Hamesha Constant!)**
* **Board Proof (`/` line):**
  * `(3, 0)` -> `3 + 0 = 3`
  * `(2, 1)` -> `2 + 1 = 3`
  * `(1, 2)` -> `1 + 2 = 3`
  * `(0, 3)` -> `0 + 3 = 3`

---

## Quick Memory Rule
* **`\` (Top-Left to Bottom-Right):** `r` aur `c` dono badhte hain -> **`r - c`**
* **`/` (Bottom-Left to Top-Right):** `r` ghat-ta hai, `c` badhta hai -> **`r + c`**

# Why Positive (`/`) & Negative (`\`) Diagonals? (X-Y Graph Logic)

Math aur graphs mein hum kisi bhi line ko hamesha **Left se Right** dekhte hain.

## 1. Visual X-Y Graph Comparison

```text
          +Y (Upar / Positive)
           ▲
           │        /  (Positive Diagonal)
           │       /   Left se Right: UPAR chadh rahi hai (+ Slope)
           │      /
  -X ◄─────┼─────/────────────► +X (Right)
           │    /  \
           │        \  (Negative Diagonal)
           │         \ Left se Right: NEECHE gir rahi hai (- Slope)
           ▼
          -Y (Neeche / Negative)
```

---

## 2. Easy Graph Example (Left to Right Rule)

* **Positive Diagonal (`/`) -> Upar Chadhti Line:**
  * Jaise-jaise aap Right (`+X`) jaate hain, line **upar (`+Y`)** ki taraf jaati hai.
  * **Example:** `(1, 1)` -> `(2, 2)` -> `(3, 3)` (Value badh rahi hai = **Positive**).
  * **Chessboard Formula:** **`r + c`**

* **Negative Diagonal (`\`) -> Neeche Girti Line:**
  * Jaise-jaise aap Right (`+X`) jaate hain, line **neeche (`-Y`)** ki taraf girti hai.
  * **Example:** `(1, 3)` -> `(2, 2)` -> `(3, 1)` (Value kam ho rahi hai = **Negative**).
  * **Chessboard Formula:** **`r - c`**

---

## 3. One-Line Memory Lock
* **`/`** = Graph mein **upar** jaata hai (**Positive**) -> Formula mein **`+`** (`r + c`)
* **`\`** = Graph mein **neeche** girta hai (**Negative**) -> Formula mein **`-`** (`r - c`)