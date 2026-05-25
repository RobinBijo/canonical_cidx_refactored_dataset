# Chain Indexing Smell Detection & Refactoring Framework (Updated Taxonomy)

## Project Context

This framework defines the updated taxonomy, classification rules, and response generation workflow for AI agents analyzing the **Chain Indexing** ML code smell in ML/DL repositories.

The project is based on the ML-specific code smell taxonomy from the CodeSmile/ML-CS research papers.

After taxonomy refinement, the project now follows a **strict canonical interpretation** of Chain Indexing.

---

# Core Definition

## Canonical Chain Indexing

A VALID Chain Indexing smell refers specifically to **Pandas chained dataframe access using `[][]` operations**.

Examples:

```python
df['A'][0]
df['B'][1]
df['one']['two']
```

Reason:
- Pandas interprets chained indexing as multiple operations
- copy/view ambiguity may occur
- assignments may silently fail
- SettingWithCopy issues may appear
- performance and correctness risks exist

Preferred refactor:

```python
df.loc[0, 'A']
df.loc[1, 'B']
```

or:

```python
df.loc[:, ('one', 'two')]
```

---

# Updated Taxonomy

## VALID

Use VALID ONLY for canonical Pandas chained indexing patterns.

### VALID Examples

```python
value = df['A'][0]
```

```python
df['B'][1] = 10
```

```python
nested = df['one']['two']
```

### Preferred Refactor Style

```python
value = df.loc[0, 'A']
```

```python
df.loc[1, 'B'] = 10
```

---

# REJECTED

REJECTED means:
- no canonical Pandas chained indexing exists
- indexing is shallow
- indexing belongs to framework traversal
- indexing is tensor access
- indexing is artificial/non semantic
- indexing is invalid runtime behavior
- indexing is unrelated to Pandas dataframe chaining

---

# IMPORTANT TAXONOMY CHANGE

The following patterns are NO LONGER considered Chain Indexing under the updated taxonomy.

These may be preserved separately for future exploratory analysis but must NOT be labeled as canonical CIDX.

---

## REJECT: Tensor Indexing

```python
tensor[0]
hidden_states[0][0]
out.cpu()[0][0]
```

Reason:
- tensor traversal
- not Pandas chained indexing

---

## REJECT: Framework Traversal Chains

```python
self.optimizers()[0].param_groups[0]['lr']
```

```python
outputs["logits"].shape[0]
```

```python
model.state_dict()[key][0]
```

Reason:
- framework traversal
- nested object access
- not canonical Pandas dataframe indexing

---

## REJECT: Shape Access Chains

```python
result.logits.shape[0]
```

```python
tensor.shape[-1]
```

Reason:
- shape traversal only
- not dataframe chained indexing

---

## REJECT: Artificial Invalid Indexing

```python
train_dataloader[0]
torch.compile(model)[0]
config_dict['x'][0]
```

Reason:
- artificial/non semantic indexing
- invalid runtime semantics
- not Pandas dataframe chaining

---

## REJECT: Attribute Only Traversal

```python
model.config.hidden_size
```

```python
self.config.use_return_dict
```

Reason:
- no indexing chain exists

---

# Important Distinctions

## NOT every indexing operation is a smell

Reject:

```python
x[0]
dataset[0]
batch[0]
```

These are shallow indexing operations.

---

# Pandas Special Rule

Even though Pandas chains are often only depth-2:

```python
df['A'][0]
```

they are ALWAYS considered VALID because:
- they create intermediate Series objects
- they introduce SettingWithCopy ambiguity
- they are explicitly defined in the source taxonomy paper

---

# Workflow for AI Agents

## Step 1 — Ignore comments

Comments such as:

```python
# Chain indexing smell
```

are unreliable.

Always analyze actual semantics.

---

## Step 2 — Identify whether Pandas dataframe chaining exists

Ask:

> Is this expression performing chained dataframe access using Pandas `[][]` semantics?

If NO:
- reject as canonical CIDX

---

## Step 3 — Verify it is truly Pandas based

Strong indicators:
- `df[...]`
- `.loc[]`
- `.iloc[]`
- `pd.DataFrame`
- dataframe column access
- dataframe chained assignment

---

## Step 4 — Generate safe refactor

Preferred:
- `.loc[]`
- `.iloc[]`

Avoid:
- unnecessary temp variables
- over decomposition

---

## Step 5 — Preserve runtime behavior

Refactor must:
- preserve logic
- preserve assignment semantics
- avoid introducing NameError
- avoid changing execution flow

---

# Response Generation Rules

## VALID Response Format

```markdown
## VALID

### 1. Smelly Lines + Code

Smelly Lines: [line_numbers]

```python
smelly_code
```

### 2. Refactoring

```python
full_refactored_code
```

### 3. Confidence

Confidence: XX%
```

---

# REJECTED Response Format

```markdown
## REJECTED

### 1. Rejection Reason

False Positive Annotation / No canonical Pandas chained indexing detected

### 2. Notes

Short explanation.
```

---

# Preferred Rejection Phrases

## Default rejection

```markdown
False Positive Annotation / No canonical Pandas chained indexing detected
```

Use for:
- tensor indexing
- framework traversal
- shape access
- attribute chains
- shallow indexing
- artificial indexing

---

# Refactoring Principles

## 1. Preserve semantics

Never:
- change runtime behavior
- silently alter logic
- remove meaningful operations

---

## 2. Prefer direct Pandas fixes

Preferred:

```python
df.loc[0, 'A']
```

Avoid unnecessary extraction unless required.

---

## 3. Avoid over refactoring

Do NOT create meaningless variables such as:

```python
temp1 = df['A']
temp2 = temp1[0]
```

---

## 4. Ignore injected comments

Dataset comments are noisy and unreliable.

Code semantics are the source of truth.

---

# Final Classification Heuristic

## VALID

ONLY:
- canonical Pandas dataframe chained indexing

Examples:

```python
df['A'][0]
df['B'][1]
```

---

## REJECTED

Everything else:
- tensor traversal
- framework traversal
- shape access
- attribute chains
- artificial indexing
- shallow indexing
- invalid runtime semantics

---

# Important Research Note

The extracted dataset originally contained many broader traversal/indexing patterns beyond the official paper definition.

These broader traversal patterns may be preserved separately for future exploratory research but are NOT part of the final canonical Chain Indexing dataset.
