from typing import cast
from edgar import set_identity, Company
from edgar.entity.filings import EntityFiling
from edgar.company_reports.ten_k import TenK

set_identity("Your Name your.email@example.com")

company = Company("MSFT")

filings = company.get_filings(form="10-K")

latest = filings.latest()

if not isinstance(latest, EntityFiling):
   print("No filing found.")
else:
   print(latest)
   tenk = cast(TenK, latest.obj())

   print(tenk.income_statement)
   print(tenk.balance_sheet)
   print(tenk.cash_flow_statement)
