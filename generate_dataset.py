import pandas as pd
import random
import itertools

# Set seed for reproducibility
random.seed(42)

# Define attribute values
overall_gpa_values = [">3.6", "2.8-3.6", "2.0-2.8"]
faculty_values = ["Science", "Management", "Humanities"]
fee_values = ["High", "Mid", "Low"]
program_values = ["CSIT", "BITM", "BCA", "Computer Engineering"]
scholarship_values = ["Yes", "No"]
modern_labs_values = ["Good", "Average", "Poor"]
admission_comp_values = ["Hard", "Medium", "Easy"]
eca_values = ["Good", "Average", "Poor"]
infrastructure_values = ["Excellent", "Good", "Average", "Poor"]
teaching_focus_values = ["Practical", "Balanced", "Theory"]

# College tiers
high_tier_colleges = ["St Xavier", "Pulchowk", "KEC", "NEC"]
mid_tier_colleges = ["Prime", "NCCS", "Madan Bhandari", "Morgan International"]
low_tier_colleges = ["ASCOL", "ASMT", "Sarswati College", "Thames International"]

def generate_high_tier_row(college):
    """Generate a row for high tier college"""
    # GPA mostly >3.6 (80% chance)
    gpa = ">3.6" if random.random() < 0.8 else "2.8-3.6"
    
    # Faculty - any
    faculty = random.choice(faculty_values)
    
    # Fee - High or Mid (mostly High)
    fee = "High" if random.random() < 0.7 else "Mid"
    
    # Program - any
    program = random.choice(program_values)
    
    # Scholarship - less common in high tier (30% chance)
    scholarship = "Yes" if random.random() < 0.3 else "No"
    
    # Modern Labs - Good (90% chance)
    modern_labs = "Good" if random.random() < 0.9 else "Average"
    
    # Admission Competitiveness - Hard or Medium
    admission_comp = random.choice(["Hard", "Medium"]) if random.random() < 0.85 else "Hard"
    
    # ECA - Good or Average (mostly Good)
    eca = "Good" if random.random() < 0.7 else "Average"
    
    # Infrastructure - Excellent or Good
    infrastructure = random.choice(["Excellent", "Good"])
    
    # Teaching Focus - Balanced or Practical
    teaching_focus = random.choice(["Balanced", "Practical"])
    
    return [gpa, faculty, fee, program, scholarship, modern_labs, 
            admission_comp, eca, infrastructure, teaching_focus, college]

def generate_mid_tier_row(college):
    """Generate a row for mid tier college"""
    # GPA mostly 2.8-3.6 (70%), sometimes >3.6 (25%)
    rand = random.random()
    if rand < 0.7:
        gpa = "2.8-3.6"
    elif rand < 0.95:
        gpa = ">3.6"
    else:
        gpa = "2.0-2.8"
    
    # Faculty - any
    faculty = random.choice(faculty_values)
    
    # Fee - Mid (80% chance)
    fee = "Mid" if random.random() < 0.8 else random.choice(["High", "Low"])
    
    # Program - any
    program = random.choice(program_values)
    
    # Scholarship - moderate (40% chance)
    scholarship = "Yes" if random.random() < 0.4 else "No"
    
    # Modern Labs - Average to Good
    modern_labs = random.choice(["Good", "Average", "Average"])  # More weight on Average
    
    # Admission Competitiveness - Medium or Easy
    admission_comp = random.choice(["Medium", "Medium", "Easy"])  # More weight on Medium
    
    # ECA - Average or Good
    eca = random.choice(["Good", "Average", "Average"])
    
    # Infrastructure - Average to Good
    infrastructure = random.choice(["Good", "Average", "Average"])
    
    # Teaching Focus - Balanced or Practical
    teaching_focus = random.choice(["Balanced", "Practical", "Theory"])
    
    return [gpa, faculty, fee, program, scholarship, modern_labs, 
            admission_comp, eca, infrastructure, teaching_focus, college]

def generate_low_tier_row(college):
    """Generate a row for low tier college"""
    # GPA mostly 2.0-2.8 or 2.8-3.6
    gpa = random.choice(["2.0-2.8", "2.8-3.6", "2.8-3.6"])  # More weight on 2.8-3.6
    
    # Faculty - any
    faculty = random.choice(faculty_values)
    
    # Fee - Low or Mid
    fee = random.choice(["Low", "Low", "Mid"])  # More weight on Low
    
    # Program - any
    program = random.choice(program_values)
    
    # Scholarship - more common (50% chance)
    scholarship = "Yes" if random.random() < 0.5 else "No"
    
    # Modern Labs - Poor or Average
    modern_labs = random.choice(["Poor", "Average", "Average"])
    
    # Admission Competitiveness - Easy or Medium
    admission_comp = random.choice(["Easy", "Easy", "Medium"])  # More weight on Easy
    
    # ECA - Poor or Average
    eca = random.choice(["Poor", "Average", "Average"])
    
    # Infrastructure - Poor or Average
    infrastructure = random.choice(["Poor", "Average", "Average"])
    
    # Teaching Focus - Theory mostly
    teaching_focus = random.choice(["Theory", "Theory", "Balanced"])  # More weight on Theory
    
    return [gpa, faculty, fee, program, scholarship, modern_labs, 
            admission_comp, eca, infrastructure, teaching_focus, college]

# Generate 200 rows
dataset = []
generated_set = set()  # To track unique rows

# Distribution: 60 high tier, 80 mid tier, 60 low tier
distributions = (
    [(generate_high_tier_row, college) for college in high_tier_colleges for _ in range(15)] +
    [(generate_mid_tier_row, college) for college in mid_tier_colleges for _ in range(20)] +
    [(generate_low_tier_row, college) for college in low_tier_colleges for _ in range(15)]
)

# Shuffle to mix the colleges
random.shuffle(distributions)

attempts = 0
max_attempts = 10000

while len(dataset) < 200 and attempts < max_attempts:
    attempts += 1
    
    # Pick a random generation function and college
    gen_func, college = random.choice(distributions)
    row = gen_func(college)
    
    # Convert to tuple for set checking
    row_tuple = tuple(row)
    
    # Check if row is unique
    if row_tuple not in generated_set:
        generated_set.add(row_tuple)
        dataset.append(row)

# Create DataFrame
columns = ["Overall_GPA", "Faculty", "Fee", "Program", "Scholarship", 
           "Modern_Labs", "Admission_Competitiveness", "ECA_Availability", 
           "Infrastructure", "Teaching_Focus", "College"]

df = pd.DataFrame(dataset, columns=columns)

# Save to TSV file
df.to_csv("generated_dataset.tsv", sep="\t", index=False)

# Also save as CSV for easier viewing
df.to_csv("generated_dataset.csv", index=False)

# Save as Excel
df.to_excel("generated_dataset.xlsx", index=False)

print(f"Generated {len(dataset)} unique rows")
print(f"\nFirst 10 rows:")
print(df.head(10).to_string())
print(f"\nDataset saved to:")
print("  - generated_dataset.tsv")
print("  - generated_dataset.csv")
print("  - generated_dataset.xlsx")

# Print statistics
print(f"\n=== Dataset Statistics ===")
print(f"\nCollege distribution:")
print(df['College'].value_counts().sort_index())
print(f"\nGPA distribution:")
print(df['Overall_GPA'].value_counts())
print(f"\nTier-wise GPA distribution:")
for tier_name, colleges in [("High Tier", high_tier_colleges), 
                              ("Mid Tier", mid_tier_colleges), 
                              ("Low Tier", low_tier_colleges)]:
    print(f"\n{tier_name}:")
    tier_df = df[df['College'].isin(colleges)]
    print(tier_df['Overall_GPA'].value_counts())

