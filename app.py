import streamlit as st
from agent import SmartWarehouseAgent
import os

# Create a sample data file for the demo
if not os.path.exists("data.csv"):
with open("data.csv", "w") as f:
f.write("SKU,Description,Demand_Category,Current_Location,Storage_Zone\n")
f.write("SKU001,Laptop Charger,A,Shelf_A1,A_Zone\n")
f.write("SKU002,USB-C Cable,A,Shelf_A2,A_Zone\n")
f.write("SKU003,Wireless Mouse,B,Shelf_B1,B_Zone\n")
f.write("SKU004,Bluetooth Keyboard,B,Shelf_B2,B_Zone\n")
f.write("SKU005,Monitor Stand,C,Shelf_C1,C_Zone\n")
f.write("SKU006,Webcam,B,Shelf_A3,A_Zone\n")
f.write("SKU007,HDMI Cable,A,Shelf_B3,B_Zone\n")
f.write("SKU008,Mouse Pad,C,Shelf_C2,C_Zone\n")
f.write("SKU009,Laptop Stand,B,Shelf_A4,A_Zone\n")
f.write("SKU010,Ethernet Cable,A,Shelf_B4,B_Zone\n")
f.write("SKU011,Monitor,B,Shelf_A5,A_Zone\n")
f.write("SKU012,Keyboard,A,Shelf_B5,B_Zone\n")
f.write("SKU013,Headphones,B,Shelf_C3,C_Zone\n")
f.write("SKU014,Speaker,C,Shelf_A6,A_Zone\n")
f.write("SKU015,Microphone,C,Shelf_B6,B_Zone\n")
f.write("SKU016,Desk Lamp,C,Shelf_C4,C_Zone\n")

# Initialize the AI agent
agent = SmartWarehouseAgent("data.csv")

# Streamlit App UI
st.set_page_config(page_title="Smart Space Management Agent", layout="wide")

st.markdown("""
<style>
.main-header {
font-size: 42px;
font-weight: bold;
color: #4CAF50;
text-align: center;
margin-bottom: 20px;
}
.sub-header {
font-size: 24px;
color: #666;
text-align: center;
margin-bottom: 30px;
}
.chat-container {
border: 2px solid #ddd;
border-radius: 10px;
padding: 20px;
height: 500px;
overflow-y: auto;
background-color: #f9f9f9;
}
.user-message {
text-align: right;
background-color: #e0f7fa;
padding: 10px;
border-radius: 15px;
margin: 10px 0;
word-wrap: break-word;
}
.agent-message {
text-align: left;
background-color: #f1f8e9;
padding: 10px;
border-radius: 15px;
margin: 10px 0;
word-wrap: break-word;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-header">🤖 Smart Space Management Agent</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">AI-Driven Warehouse Space Optimization</div>', unsafe_allow_html=True)

# Initialize chat history and state for redirection
if "messages" not in st.session_state:
st.session_state.messages = []
if "redirect_pending" not in st.session_state:
st.session_state.redirect_pending = False
if "pending_query" not in st.session_state:
st.session_state.pending_query = ""

# Display chat messages from history
for message in st.session_state.messages:
with st.container():
if message["role"] == "user":
st.markdown(f'<div class="user-message"><b>You:</b> {message["content"]}</div>', unsafe_allow_html=True)
else:
st.markdown(f'<div class="agent-message"><b>Agent:</b> {message["content"]}</div>', unsafe_allow_html=True)

# User input
if prompt := st.chat_input("Enter your command..."):
st.session_state.messages.append({"role": "user", "content": prompt})
with st.container():
st.markdown(f'<div class="user-message"><b>You:</b> {prompt}</div>', unsafe_allow_html=True)

if st.session_state.redirect_pending:
if prompt.lower() == "yes":
response = agent.redirect_to_human(st.session_state.pending_query)
st.session_state.redirect_pending = False
st.session_state.pending_query = ""
else:
response = "Okay, your query will not be redirected. How else can I help?"
st.session_state.redirect_pending = False
st.session_state.pending_query = ""
else:
with st.spinner("Thinking..."):
response = agent.process_query(prompt)
if response == "confirm_redirect":
response = "Would you like me to redirect your query to a human agent? (yes/no)"
st.session_state.redirect_pending = True
st.session_state.pending_query = prompt

st.session_state.messages.append({"role": "agent", "content": response})
with st.container():
st.markdown(f'<div class="agent-message"><b>Agent:</b> {response}</div>', unsafe_allow_html=True)

