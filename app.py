import streamlit as st

st.title("🌾 BRIAN KIPTOO FARM APP 🇰🇪")
st.write("Made in Machakos, Kenya")

choice = st.selectbox("What do you want?", ["Maize", "Chicken"])

if choice == "Maize":
    acres = st.number_input("How many acres?", min_value=1)
    bags_needed = acres * 2
    cost = bags_needed * 4500
    harvest = acres * 12
    income = harvest * 4500
    profit = income - cost
    st.success(f"You need {bags_needed} bags. Cost KSh {cost}")
    st.success(f"Harvest {harvest} bags. Income KSh {income}")
    st.success(f"🏆 YOUR PROFIT: KSh {profit}")

if choice == "Chicken":
    chickens = st.number_input("How many chickens?", min_value=1)
    feed_kg = chickens * 4
    feed_cost = feed_kg * 90
    eggs = chickens * 20
    egg_money = eggs * 20
    profit2 = egg_money - feed_cost
    st.success(f"Feed {feed_kg} kg. Cost KSh {feed_cost}")
    st.success(f"Eggs {eggs}. Income KSh {egg_money}")
    st.success(f"🏆 YOUR PROFIT: KSh {profit2}")
