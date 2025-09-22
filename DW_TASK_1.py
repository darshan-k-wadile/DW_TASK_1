import matplotlib.pyplot as plt

# Sample dataset (Population distribution by age groups in India 2022)
age_groups = ["0-14 years", "15-64 years", "65+ years"]
population_percent = [25.7, 67.3, 7.0]  # in percentage

# Create bar chart
bars = plt.bar(age_groups, population_percent, color=["gold", "skyblue", "pink"])

# Add labels and title
plt.xlabel("Age Groups")
plt.ylabel("Population (%)")
plt.title("India's Population Distribution by Age (2022)")
plt.grid(axis="y", linestyle="--", alpha=0.7)

# Add values on top of bars
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, height + 1,
             f"{height}%", ha='center', va='bottom', fontsize=10, fontweight='bold')

# Show chart
plt.show()
