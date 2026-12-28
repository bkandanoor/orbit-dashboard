# Validates the face against Google's Watch Face Format v2 schema.
# First: git clone https://github.com/google/watchface
import os, sys, xmlschema
xsd = os.environ.get("WFF_XSD", "watchface/third_party/wff/specification/documents/2/watchface.xsd")
errors = list(xmlschema.XMLSchema11(xsd).iter_errors("res/raw/watchface.xml"))
print(len(errors), "errors")
for e in errors[:10]: print((e.reason or "")[:300], "|", e.path)
sys.exit(1 if errors else 0)
