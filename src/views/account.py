from pydantic import AwareDatetime, BaseModel, PositiveFloat


class AccountOut(BaseModel):
    id: int
    user_id: int
    balance: float
    created_at: AwareDatetime


class TransactionOut(BaseModel):
    id: int
    account_id: int
    type: str
    amount: PositiveFloat
    timestamp: AwareDatetime
