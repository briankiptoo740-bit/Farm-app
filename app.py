import streamlit as st

st.markdown("""
<style>
.main { background-color: #e8f5e9; }
h1 { color: #1b5e20; text-align: center; }
</style>
""", unsafe_allow_html=True)

st.title("🌾 BRIAN KIPTOO FARM APP 🇰🇪")
st.write("### Made in Machakos, Kenya 🇰🇪 | Smart Farmer Calculator")
st.divider()

choice = st.selectbox("👉 What do you want to calculate?", ["🌽 Maize", "🐔 Chicken", "🐄 Cow", "🥬 Vegetables"])

if choice == "🌽 Maize":
    st.subheader("🌽 Maize Calculator")
    acres = st.number_input("How many acres?", min_value=1)
    bags_needed = acres * 2
    cost = bags_needed * 4500
    harvest = acres * 12
    income = harvest * 4500
    profit = income - cost
    st.success(f"🌱 You need {bags_needed} bags of seed. Cost KSh {cost}")
    st.success(f"🌾 Harvest {harvest} bags. Income KSh {income}")
    st.success(f"🏆 YOUR PROFIT: KSh {profit}")

if choice == "🐔 Chicken":
    st.subheader("🐔 Chicken Calculator")
    chickens = st.number_input("How many chickens?", min_value=1)
    feed_kg = chickens * 4
    feed_cost = feed_kg * 90
    eggs = chickens * 20
    egg_money = eggs * 20
    profit2 = egg_money - feed_cost
    st.success(f"🍽️ Feed {feed_kg} kg. Cost KSh {feed_cost}")
    st.success(f"🥚 Eggs {eggs}. Income KSh {egg_money}")
    st.success(f"🏆 YOUR PROFIT: KSh {profit2}")

if choice == "🐄 Cow":
    st.subheader("🐄 Cow / Milk Calculator")
    cows = st.number_input("How many cows?", min_value=1)
    milk_per_day = cows * 10
    milk_money_day = milk_per_day * 50
    milk_money_month = milk_money_day * 30
    feed_cost_month = cows * 3000
    profit3 = milk_money_month - feed_cost_month
    st.success(f"🥛 Milk {milk_per_day} litres per day")
    st.success(f"💰 Milk Income per month KSh {milk_money_month}")
    st.success(f"🍽️ Feed Cost per month KSh {feed_cost_month}")
    st.success(f"🏆 YOUR PROFIT PER MONTH: KSh {profit3}")

if choice == "🥬 Vegetables":
    st.subheader("🥬 Vegetables (Sukuma / Cabbage) Calculator")
    beds = st.number_input("How many beds?", min_value=1)
    seed_cost = beds * 500
    harvest_kg = beds * 80
    income_veg = harvest_kg * 40
    profit_veg = income_veg - seed_cost
    st.success(f"🌱 Seed Cost KSh {seed_cost}")
    st.success(f"🥬 Harvest {harvest_kg} kg. Income KSh {income_veg}")
    st.success(f"🏆 YOUR PROFIT: KSh {profit_veg}")

st.divider()
st.write("Made with ❤️ by Brian Kiptoo - Machakos")
