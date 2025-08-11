import pandas as pd
import matplotlib.pyplot as plt
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
import os

# Load dataset
df = pd.read_csv("road_accidents.csv")

# --- Data Analysis ---
top_states = df["State Name"].value_counts().head(10)
severity_counts = df["Accident Severity"].value_counts()
yearly_trend = df.groupby("Year").size()
top_cities = df["City Name"].value_counts().head(10)

# --- Create Charts ---
plt.figure(figsize=(8, 5))
top_states.plot(kind='bar', color='skyblue')
plt.title("Top 10 States with Most Accidents")
plt.xlabel("State")
plt.ylabel("Number of Accidents")
plt.tight_layout()
plt.savefig("top_states.png")
plt.close()

plt.figure(figsize=(6, 6))
severity_counts.plot(kind='pie', autopct='%1.1f%%', startangle=90)
plt.title("Accident Severity Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("severity_pie.png")
plt.close()

plt.figure(figsize=(8, 5))
yearly_trend.plot(kind='line', marker='o', color='green')
plt.title("Yearly Accident Trend")
plt.xlabel("Year")
plt.ylabel("Number of Accidents")
plt.grid(True)
plt.tight_layout()
plt.savefig("yearly_trend.png")
plt.close()

# --- Create PDF Report ---
styles = getSampleStyleSheet()
doc = SimpleDocTemplate("accident_report.pdf", pagesize=A4)
story = []

story.append(Paragraph("<b>Road Accident Analysis Report</b>", styles['Title']))
story.append(Spacer(1, 20))

# Add Charts
story.append(Paragraph("Top 10 States with Most Accidents", styles['Heading2']))
story.append(Image("top_states.png", width=400, height=250))
story.append(Spacer(1, 15))

story.append(Paragraph("Accident Severity Distribution", styles['Heading2']))
story.append(Image("severity_pie.png", width=350, height=300))
story.append(Spacer(1, 15))

story.append(Paragraph("Yearly Accident Trend", styles['Heading2']))
story.append(Image("yearly_trend.png", width=400, height=250))
story.append(Spacer(1, 20))

# Table for Top Cities
story.append(Paragraph("Top 10 Cities with Most Accidents", styles['Heading2']))

table_data = [["Rank", "City", "Number of Accidents"]]
for i, (city, count) in enumerate(top_cities.items(), start=1):
    table_data.append([i, city, count])

table = Table(table_data, colWidths=[50, 200, 150])
table_style = TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (-1, -1), 10),
    ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
    ('GRID', (0, 0), (-1, -1), 0.5, colors.black),
])

# Highlight most dangerous city in red
table_style.add('BACKGROUND', (0, 1), (-1, 1), colors.lightcoral)
table.setStyle(table_style)

story.append(table)

# Build PDF
doc.build(story)
print("✅ Accident report with charts & table saved as 'accident_report.pdf'")
