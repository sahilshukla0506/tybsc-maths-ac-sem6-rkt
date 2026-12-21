# T.Y.B.Sc. Mathematics (Sem VI) — Applied Component (RKT College)

Complete syllabus, Unit 1–3 notes, journal, and **Practicals 1–8** (runnable **Java** and **Python** source files + PDFs + individual READMEs) for **T.Y.B.Sc. Mathematics — Semester VI (Applied Component)** at **R. K. Talreja College**.

---

## Syllabus, Journal & Notes

| Section | File(s) |
| :--- | :--- |
| **Syllabus** | [ac-tybsc-syllabus-2018-19.pdf](syllabus/ac-tybsc-syllabus-2018-19.pdf) |
| **Journal** | [tymaths-journal.pdf](journal/tymaths-journal.pdf) |
| **Combined Notes** | [ac-sem-vi-notes.pdf](notes/ac-sem-vi-notes.pdf) |
| **Unit 1** | [Chap 1](notes/unit-1/unit-1-chap-1.pdf) · [Chap 2](notes/unit-1/unit-1-chap-2.pdf) · [Chap 3](notes/unit-1/unit-1-chap-3.pdf) |
| **Unit 2** | [Chap 1](notes/unit-2/unit-2-chap-1.pdf) · [Chap 2](notes/unit-2/unit-2-chap-2.pdf) · [Chap 3](notes/unit-2/unit-2-chap-3.pdf) |
| **Unit 3** | [Chap 1](notes/unit-3/unit-3-chap-1.pdf) · [Chap 2](notes/unit-3/unit-3-chap-2.pdf) · [Chap 3](notes/unit-3/unit-3-chap-3.pdf) · [Chap 4](notes/unit-3/unit-3-chap-4.pdf) |

---

## Practicals 1–8 (Code + PDF + Individual READMEs)

| # | Practical | Language | Source File(s) |
| :---: | :--- | :--- | :--- |
| 1 | [Multiplication Table GUI](practicals/practical-01-tkinter-multiplication-table/) | Python (`tkinter`) | `multiplication_table.py` |
| 2 | [Graphics, Font & Color Applet](practicals/practical-02-java-graphics-applet/) | Java (`Applet`, JDK 8) | `GraphicsMethods.java` |
| 3 | [Simple Calculator GUI](practicals/practical-03-java-calculator/) | Java (`Swing` / `AWT`) | `Calculator.java` |
| 4 | [Compound Interest & Leibniz π Approximation](practicals/practical-04-compound-interest-and-pi/) | Python | `compound_interest.py`, `approximate_pi.py` |
| 5 | [Base Conversions & Caesar Cipher](practicals/practical-05-conversions-and-caesar-cipher/) | Python | `decimal_to_octal.py`, `caesar_cipher.py`, `decimal_to_binary.py`, `decimal_to_binary_string.py` |
| 6 | [Median & Hexadecimal to Binary](practicals/practical-06-median-and-hex-to-binary/) | Python | `median.py`, `hex_to_binary.py` |
| 7 | [Enhanced Table, Unit Converter & Fraction Calculator](practicals/practical-07-table-unit-fraction-calc/) | Python | `enhanced_multiplication_table.py`, `unit_converter.py`, `fraction_calculator.py` |
| 8 | [Graphical Equation Solver & Factor Finder](practicals/practical-08-sympy-equation-solver-factor/) | Python (`sympy`) | `graphical_equation_solver.py`, `factor_finder.py` |

---

## How to Run
- **Python programs (Practicals 1, 4–8):**
  ```bash
  python3 <filename>.py
  ```
  For **Practical 8**, install SymPy & Matplotlib first:
  ```bash
  pip install sympy matplotlib
  ```
- **Java Calculator (Practical 3):**
  ```bash
  javac Calculator.java
  java Calculator
  ```
- **Java Applet (Practical 2):**
  > **JDK 8 required:** `java.applet.Applet` and `appletviewer` were deprecated in JDK 9 and removed in newer JDKs. Run with JDK 8:
  ```bash
  javac GraphicsMethods.java
  appletviewer GraphicsMethods.java
  ```
