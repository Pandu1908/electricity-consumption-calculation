# Smart Electricity Saver

hours = float(input("Enter appliance usage hours: "))
power = float(input("Enter appliance power (Watts): "))

energy = (power * hours) / 1000

print("\n💡 ELECTRICITY REPORT")
print("Energy used:", round(energy, 2), "kWh")

if energy > 5:
    print("⚠️ High electricity consumption!")
else:
    print("✅ Electricity usage is normal.")
