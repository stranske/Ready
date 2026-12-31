import json
import os
import sys
from pathlib import Path

root=Path(__file__).resolve().parents[3];repo=root/'[LOCAL_WORKSPACE]/Travel-Plan-Permission';sys.path[:0]=[str(repo),str(repo/'src')]
os.environ.update(TPP_BASE_URL='http://127.0.0.1:38474',TPP_OIDC_PROVIDER='google',TPP_AUTH_MODE='bootstrap-token',TPP_BOOTSTRAP_SIGNING_SECRET='bootstrap-secret-123',TPP_HANDOFF_SIGNING_SECRET='synthetic-audit-signing-material')
from tests.python.test_http_service import _expense_form_payload, _seed_manager_review
from travel_plan_permission.http_service import PlannerProposalStore, create_app
from travel_plan_permission.planner_auth import mint_bootstrap_token
from travel_plan_permission.security import Permission

store=PlannerProposalStore();_seed_manager_review(store)
p=Path(__file__).resolve().parent
(p/'synthetic-expense.json').write_text(json.dumps(_expense_form_payload()))
t=mint_bootstrap_token(subject='audit-reviewer',permissions=tuple(Permission),provider='google',secret='bootstrap-secret-123',expires_in_seconds=600)
(p/'synthetic-auth.json').write_text(json.dumps({'Authorization':'Bearer '+t}))
import uvicorn

uvicorn.run(create_app(store),host='127.0.0.1',port=38474,access_log=False)
