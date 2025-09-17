import pandas as pd
df = pd.read_csv("students data.csv")

grade_stats = df.groupby("Grade")[["Math","English","Science"]].agg(["mean","max","min","count"])

###Find top performers in each subject

top_Math = df.loc[df.groupby("Grade")["Math"].idxmax(), ["Grade","Name","Math"]]
top_English = df.loc[df.groupby("Grade")["English"].idxmax(), ["Grade","Name","English"]]
top_Science = df.loc[df.groupby("Grade")["Science"].idxmax(), ["Grade","Name","Science"]]


###Calculate class averages and rankings

df["average"] = df[["Math","English","Science"]].mean(axis=1)
df["rank"] = df.groupby("Grade")["average"].rank(ascending=False, method="dense")


 ### Assign Letter Grades
def letter_grade(score):
    if score >= 90: return "A"
    elif score >= 80: return "B"
    elif score >= 70: return "C"
    elif score >= 60: return "D"
    else: return "F"

df["letter_grade"] = df["average"].apply(letter_grade)

### Categorize performance
df["performance"] = pd.cut(df["average"],
                           bins=[0,60,75,90,100],
                           labels=["Needs Improvement","Average","Good","Excellent"])


###  Compute percentile ranking
df["percentile"] = df["average"].rank(pct=True) * 100


### Create pivot tables for grade analysis
pivot = pd.pivot_table(df,
                       values=["Math","English","Science","average"],
                       index="Grade",
                       aggfunc="mean")


###Cross-tab performance vs. extracurricular activities

cross_tab = pd.crosstab(df["performance"], df["Activities"])


#print

#1.grade stats 

print(grade_stats)

#2.Find top performers in each subject
print(top_Math)
print(top_English)
print(top_Science)

#3.Calculate class averages and rankings

print(df)

 #4. Assign Letter Grades
 
print(df)
 
 # 5.Categorize performance
 
print(df)
 
 # 6. Compute percentile ranking
 
print(df)
 
 #7. Create pivot tables for grade analysis
 
print(pivot)
 
 #Cross-tab performance vs. extracurricular activities
 
print(cross_tab)
 
 
