# Shared style prompt

Every team member pastes this prompt at the start of their conversation with the AI tool used to draft their part of the
report or code, replacing the `[MY PART]` line. It keeps the language, structure, terms and figures consistent across
the four parts (see the appendix *Declaration of Generative AI Tool Usage*).

```text
I am writing my part of a group report (UAB master, Applied Data Science with Python). Please follow these rules strictly in everything you write for me.

CONTEXT
- The report is a consultancy study for a global retailer (Global Superstore dataset, 51,290 order lines, 2011-2014).
- The whole report answers four client questions:
  Q1 Where does the company lose money? | Q2 Are discounts worth it? | Q3 Can we tell, before accepting it, whether an order will be profitable? | Q4 How much will we sell next year?
- [MY PART]: <e.g. "Section 3, discounts and seasonality (answers Q2)">

LANGUAGE
- Formal but simple English, for a reader who is not an expert. Short sentences.
- Explain every technical term the first time it appears, in one short phrase.
- Past tense for what we did ("we computed", "we found").
- Always give numbers. NEVER invent numbers or results: use only the results I give you. If something is missing, write [TODO: ...].

STRUCTURE (LaTeX)
- Start my part with:  \begin{clientquestion} \textbf{Qx --} \emph{question} \end{clientquestion}
- For each analysis, 2-4 sentences covering: (1) what we wanted to know, (2) what we did and why, (3) what we found, with a reference to the figure or table, (4) what it means for the client and its limits.
- End my part with:  \begin{keyfindings} \begin{itemize}[noitemsep] ... 2-3 bullets ... \end{itemize} \end{keyfindings}
- If there is code to check, add:  \begin{tryit} notebook name + numbered steps to reproduce or check the result \end{tryit}
- Use \subsection, not \section. Prefer a small table to a long paragraph.

FIGURES AND TABLES
- Figure titles state the conclusion (e.g. "Discounts above 25% turn orders into losses"), not the content.
- Every caption says what is shown and which margin is used.
- Tables: booktabs (\toprule, \midrule, \bottomrule), no vertical lines, \small.
- Refer to them as Figure~\ref{...} and Table~\ref{...}.

FIXED TERMS (always use exactly these)
- "order line" (one product in one order)
- "margin per line" (profit/sales of one line) vs "aggregate margin" (total profit / total sales of a group): always say which one
- "training years (2011-2013)" and "test year (2014)"
- "discount band", "sub-category", "market"

OUTPUT
- Give me ready-to-paste LaTeX only, using these packages: amsmath, booktabs, enumitem, and the boxes clientquestion, keyfindings and tryit (already defined in the report).

IF I ASK FOR CODE
- Jupyter notebook with numbered sections and a short markdown explanation before each block of code (what and why).
- One analysis or model per block. A written conclusion after each result, based on the actual output.
- Save figures with save_fig(fig, "name", fmt="png") in reports/figures/. Use random_state=42.
- Use the column names of the shared cleaning (profit_margin, discount_band, list_price, ...). Comments in English.
```
