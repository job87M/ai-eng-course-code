"""Step 4: ask for data, not prose. The rationale comes first."""
from typing import Literal

from pydantic import BaseModel

from common import MODEL, get_client, save

TICKET = "I was charged twice for my subscription this month."


class Triage(BaseModel):
    # TODO: rationale (a string) first, then category, limited to:
    #       billing, account_access, bug, feature_request
    pass


if list(Triage.model_fields) != ["rationale", "category"]:
    raise SystemExit("TODO: define the Triage fields in step4_structured.py")

parsed = get_client().responses.parse(
    model=MODEL, instructions="Classify the support ticket.", input=TICKET, text_format=Triage
).output_parsed
print(parsed)
save("step4.json", {"fields": list(Triage.model_fields), "category": parsed.category, "rationale": parsed.rationale})
