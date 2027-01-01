# Build and test

Run the following from the repository root.

```text
blood check
blood test --engine vm
blood build -o build/app
```

The documentation site is built with Python 3.

```text
python scripts/build_docs.py
python -m http.server 8000 --directory site
```

The site is documentation only. Application implementation and integration tests remain open.
