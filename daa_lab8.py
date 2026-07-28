import streamlit as st
from itertools import permutations

INF = float("inf")

# -------------------------------
# Brute Force TSP Function
# -------------------------------
def tsp_brute_force(cost, n):
    cities = list(range(1, n))
    best_cost = INF
    best_path = None

    for perm in permutations(cities):
        path = [0] + list(perm) + [0]
        current_cost = sum(cost[path[i]][path[i + 1]] for i in range(n))

        if current_cost < best_cost:
            best_cost = current_cost
            best_path = path

    return best_path, best_cost


# -------------------------------
# Streamlit UI
# -------------------------------
st.set_page_config(page_title="TSP Brute Force", page_icon="🗺️", layout="wide")

st.title("🗺️ Traveling Salesman Problem (Brute Force)")
st.write("Finds the optimal tour using the Brute Force algorithm.")

# Cost Matrix
cost = [
    [INF, 10, 8, 9, 7],
    [10, INF, 10, 5, 6],
    [8, 10, INF, 8, 9],
    [9, 5, 8, INF, 6],
    [7, 6, 9, 6, INF],
]

cities = ["A", "B", "C", "D", "E"]
n = len(cities)

st.subheader("Cost Matrix")

display_matrix = []

for row in cost:
    display_matrix.append(
        ["INF" if x == INF else x for x in row]
    )

st.table(display_matrix)

if st.button("Find Optimal Tour"):

    best_path, best_cost = tsp_brute_force(cost, n)

    st.success("Optimal Tour Found!")

    st.subheader("Optimal Tour")
    st.write(" ➜ ".join(cities[i] for i in best_path))

    st.subheader("Minimum Cost")
    st.metric("Cost", best_cost)

    st.subheader("Path Details")

    for i in range(n):
        u = best_path[i]
        v = best_path[i + 1]
        st.write(
            f"**{cities[u]} → {cities[v]}** : Cost = {cost[u][v]}"
        )

    st.subheader("Summary")

    st.info(f"""
Starting City : {cities[0]}

Optimal Tour :
{" → ".join(cities[i] for i in best_path)}

Total Minimum Cost :
{best_cost}
""")
