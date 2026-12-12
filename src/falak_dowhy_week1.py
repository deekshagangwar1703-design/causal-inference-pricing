import pandas as pd
from dowhy import CausalModel

df = pd.read_csv("data/pricing_project1.csv")

causal_graph = """
digraph {
    Competitor_Price -> Price;
    Competitor_Price -> Revenue;
    Treatment -> Price;
    Price -> Revenue;
}
"""

model = CausalModel(
    data=df,
    treatment="Treatment",
    outcome="Revenue",
    graph=causal_graph
)

identified_estimand = model.identify_effect(proceed_when_unidentifiable=True)
print("CausalModel built successfully!")
print(identified_estimand)
