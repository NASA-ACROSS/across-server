import uuid

from across_server.db.models import ObservingProposal

sandy_proposal = ObservingProposal(
    id=uuid.UUID("3da50a07-39fd-4862-acc4-0e57bce144db"),
    name="Sandy's Krusty Krab Proposal",
    code="12345",
)

plankton_proposal = ObservingProposal(
    id=uuid.UUID("f40fc880-20eb-4a36-b626-3efe5f90ae06"),
    name="Plankton's Plan to STEAL THE KRABBY PATTY FORMULA! MUAHAHAHA!!!!",
    code="57341_7H3_4MUL4",
)

observing_proposals = [sandy_proposal, plankton_proposal]
