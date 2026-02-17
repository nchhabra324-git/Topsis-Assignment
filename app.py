import streamlit as st
import pandas as pd
import numpy as np
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import os

def calculate_topsis(df, weights, impacts):
    data = df.iloc[:, 1:].values
    weight_list = [float(w) for w in weights.split(',')]
    impact_list = impacts.split(',')

    rss = np.sqrt(np.sum(data**2, axis=0))
    normalized_data = data / rss

    weighted_data = normalized_data * weight_list

    ideal_best = []
    ideal_worst = []
    for i in range(len(impact_list)):
        if impact_list[i] == '+':
            ideal_best.append(np.max(weighted_data[:, i]))
            ideal_worst.append(np.min(weighted_data[:, i]))
        else:
            ideal_best.append(np.min(weighted_data[:, i]))
            ideal_worst.append(np.max(weighted_data[:, i]))

    s_plus = np.sqrt(np.sum((weighted_data - ideal_best)**2, axis=1))
    s_minus = np.sqrt(np.sum((weighted_data - ideal_worst)**2, axis=1))

    score = s_minus / (s_plus + s_minus)
    
    df['Topsis Score'] = score
    df['Rank'] = df['Topsis Score'].rank(ascending=False).astype(int)
    return df

def send_email(receiver_email, result_df):
    sender_email = "nchhabra324@gmail.com"  
    sender_password = "qwsq nhbo fuao vrou" 

    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = receiver_email
    msg['Subject'] = "TOPSIS Result File"
    body = "Hello, attached is your TOPSIS result file."
    msg.attach(MIMEText(body, 'plain'))

    result_df.to_csv("result.csv", index=False)

    attachment = open("result.csv", "rb")
    p = MIMEBase('application', 'octet-stream')
    p.set_payload((attachment).read())
    encoders.encode_base64(p)
    p.add_header('Content-Disposition', "attachment; filename= result.csv")
    msg.attach(p)

    try:
        s = smtplib.SMTP('smtp.gmail.com', 587)
        s.starttls()
        s.login(sender_email, sender_password)
        s.sendmail(sender_email, receiver_email, msg.as_string())
        s.quit()
        return True
    except Exception as e:
        st.error(f"Email failed: {e}")
        return False

st.title("TOPSIS Web Service")

uploaded_file = st.file_uploader("Upload CSV file", type="csv")
weights = st.text_input("Enter Weights (comma separated)", "1,1,1,1,1")
impacts = st.text_input("Enter Impacts (+ or -)", "+,+,-,+,+")
email_id = st.text_input("Enter Email ID to receive results")

if st.button("Submit"):
    if uploaded_file is not None:
        try:
            df = pd.read_csv(uploaded_file)

            if len(df.columns) < 3:
                st.error("File must have at least 3 columns.")
            else:
                result_df = calculate_topsis(df, weights, impacts)
                
                st.success("TOPSIS Calculated Successfully!")
                st.dataframe(result_df)

                if email_id:
                    st.write("Sending email...")
                    if send_email(email_id, result_df):
                        st.success(f"Email sent to {email_id}")
                else:
                    st.warning("No email entered, but here is your data.")
                    
        except Exception as e:
            st.error(f"Error: {e}")
    else:
        st.error("Please upload a file first.")