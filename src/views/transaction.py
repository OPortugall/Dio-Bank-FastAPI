from pydantic import AwareDatetime, BaseModel, PositiveFloat


class TransactionOut(BaseModel):
    id: int
    account_id: int
    type: str
    amount: PositiveFloat
    timestamp: AwareDatetime
