from src.config import INTERVENTION_DATE

def get_pre_post(df):
    pre = df[df["Date"] < INTERVENTION_DATE].copy()
    post = df[df["Date"] >= INTERVENTION_DATE].copy()
    return pre, post
