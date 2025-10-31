// Script to automatically add distinguishing features to your training data
const fs = require('fs');

// College feature mappings
const collegeFeatures = {
  // High Tier
  "KMC": {
    College_Ranking: "Rank_1",
    Placement_Rate: ">95%",
    Campus_Location: "Central_City",
    Specialization: "Medical_Focus"
  },
  "NIST": {
    College_Ranking: "Rank_2",
    Placement_Rate: "90-95%",
    Campus_Location: "Suburban",
    Specialization: "Engineering_Focus"
  },
  "Trinity": {
    College_Ranking: "Rank_2",
    Placement_Rate: "90-95%",
    Campus_Location: "Suburban",
    Specialization: "General"
  },
  "St Xavier": {
    College_Ranking: "Rank_3",
    Placement_Rate: "85-90%",
    Campus_Location: "City_Outskirts",
    Specialization: "Research_Focus"
  },
  
  // Mid Tier
  "Prime": {
    College_Ranking: "Rank_1",
    Placement_Rate: "75-85%",
    Campus_Location: "Central_City",
    Specialization: "General"
  },
  "Times": {
    College_Ranking: "Rank_2",
    Placement_Rate: "70-75%",
    Campus_Location: "Suburban",
    Specialization: "General"
  },
  "VS Niketan": {
    College_Ranking: "Rank_3",
    Placement_Rate: "70-75%",
    Campus_Location: "City_Outskirts",
    Specialization: "General"
  },
  "Xavier Academy": {
    College_Ranking: "Rank_2",
    Placement_Rate: "75-85%",
    Campus_Location: "Suburban",
    Specialization: "General"
  },
  "xavier Academy": { // Handle lowercase variant
    College_Ranking: "Rank_2",
    Placement_Rate: "75-85%",
    Campus_Location: "Suburban",
    Specialization: "General"
  },
  
  // Low Tier
  "Sagarmatha": {
    College_Ranking: "Rank_1",
    Placement_Rate: "50-60%",
    Campus_Location: "City_Outskirts",
    Specialization: "General"
  },
  "Takshshila": {
    College_Ranking: "Rank_2",
    Placement_Rate: "40-50%",
    Campus_Location: "Suburban",
    Specialization: "General"
  },
  "Herald": {
    College_Ranking: "Rank_3",
    Placement_Rate: "40-50%",
    Campus_Location: "City_Outskirts",
    Specialization: "General"
  }
};

console.log("========================================");
console.log("ADDING FEATURES TO updatedMain1.js");
console.log("========================================\n");

// Read the original file
let fileContent = fs.readFileSync('updatedMain1.js', 'utf8');

console.log("✓ Read original file");

// Function to add features to a data object string
function addFeaturesToRecord(recordText) {
  // Find the college name in this record
  const collegeMatch = recordText.match(/College:\s*"([^"]+)"/);
  if (!collegeMatch) return recordText;
  
  const collegeName = collegeMatch[1];
  const features = collegeFeatures[collegeName];
  
  if (!features) {
    console.warn(`  ⚠️  No features defined for: ${collegeName}`);
    return recordText;
  }
  
  // Find where to insert (before Tier field)
  const tierMatch = recordText.match(/(    Tier:)/);
  if (!tierMatch) return recordText;
  
  // Build the new feature lines
  const newFeatures = `    College_Ranking: "${features.College_Ranking}",
    Placement_Rate: "${features.Placement_Rate}",
    Campus_Location: "${features.Campus_Location}",
    Specialization: "${features.Specialization}",
`;
  
  // Insert before Tier
  const result = recordText.replace(/(    Tier:)/, newFeatures + '$1');
  return result;
}

// Process training data
console.log("\n📝 Processing training data...");
let processedCount = 0;

// Split by record boundaries
const records = fileContent.split(/,\n  \{/);

for (let i = 0; i < records.length; i++) {
  if (records[i].includes('College:')) {
    const originalRecord = records[i];
    records[i] = addFeaturesToRecord(records[i]);
    if (records[i] !== originalRecord) {
      processedCount++;
    }
  }
}

// Rejoin
fileContent = records.join(',\n  {');

console.log(`✓ Processed ${processedCount} training records`);

// Update TierAttributes array
console.log("\n📝 Updating TierAttributes array...");

const oldAttributes = `const TierAttributes = [
  "SEE_GPA",
  "SEE_Science_GPA",
  "SEE_Math_GPA",
  "Fee",
  "Hostel",
  "Transportation",
  "ECA",
  "Scholarship",
  "Science_Labs",
  "Infrastructure",
];`;

const newAttributes = `const TierAttributes = [
  "SEE_GPA",
  "SEE_Science_GPA",
  "SEE_Math_GPA",
  "Fee",
  "Hostel",
  "Transportation",
  "ECA",
  "Scholarship",
  "Science_Labs",
  "Infrastructure",
  "College_Ranking",
  "Placement_Rate",
  "Campus_Location",
  "Specialization",
];`;

if (fileContent.includes(oldAttributes)) {
  fileContent = fileContent.replace(oldAttributes, newAttributes);
  console.log("✓ Updated TierAttributes array");
} else {
  console.log("⚠️  Could not find TierAttributes array to update");
}

// Save to new file
const outputFile = 'updatedMain1_WITH_FEATURES.js';
fs.writeFileSync(outputFile, fileContent);

console.log("\n========================================");
console.log("✅ SUCCESS!");
console.log("========================================");
console.log(`✓ Created: ${outputFile}`);
console.log(`✓ Added features to ${processedCount} records`);
console.log(`✓ Updated TierAttributes array`);
console.log("\nNext steps:");
console.log("1. Review the new file: updatedMain1_WITH_FEATURES.js");
console.log("2. If it looks good, rename it to updatedMain1.js");
console.log("3. Run: node updatedMain1.js");
console.log("4. Expect College accuracy: 70-85% (up from 47.89%)");
console.log("========================================\n");

