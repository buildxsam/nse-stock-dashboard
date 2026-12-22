import streamlit as st
import yfinance as yf

st.title("📈 My First Stock Dashboard")

ticker = st.text_input("Enter an NSE Stock Ticker:", "RELIANCE.NS")
days = st.selectbox("Select Timeframe:", ("5d", "1mo", "6mo", "1y"))

if ticker:
    data = yf.Ticker(ticker).history(period=days)
    if not data.empty:
        latest_price = data["Close"].iloc[-1]
        st.metric(label=f"{ticker} Latest Price", value=f"₹{latest_price:.2f}")
        st.line_chart(data["Close"])

        st.subheader("💰 Virtual Profit & Loss Calculator")
        shares = st.number_input("How many shares did you buy?", min_value=1, value=5)
        buy_price = st.number_input("At what price per share (₹)?", min_value=1.0, value=float(round(latest_price * 0.95, 2)))

        invested = shares * buy_price
        current_val = shares * latest_price
        profit = current_val - invested

        st.write(f"**Total Invested:** ₹{invested:,.2f} | **Current Value:** ₹{current_val:,.2f}")
        if profit >= 0:
            st.success(f"Net Profit: +₹{profit:,.2f}")
        else:
            st.error(f"Net Loss: -₹{abs(profit):,.2f}")
    else:
        st.error("Stock not found! Make sure it ends with .NS")
