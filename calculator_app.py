import streamlit as st

st.set_page_config(page_title="Calculator Application", page_icon="🧮")

st.title("🧮 Calculator Application")

# ==================================================
# Operator Selection
# ==================================================

user_operator_sel = st.selectbox(
    "Select Operation",
    ["+", "-", "*", "/"]
)

# ==================================================
# Summation Logic
# ==================================================

if user_operator_sel == '+':

    user_input_sum = st.text_input(
        "Enter numbers separated by comma",
        placeholder="10,20,30"
    )

    if st.button("Calculate"):

        user_input_sum = user_input_sum.split(',')
        list_sum = [float(values_sum) for values_sum in user_input_sum]

        st.success(f"The result of Summation is: {sum(list_sum)}")

# ==================================================
# Subtraction Logic
# ==================================================

elif user_operator_sel == '-':

    val_sub_1 = st.number_input(
        "Enter first number",
        value=0.0,
        format="%.2f"
    )

    val_sub_2 = st.number_input(
        "Enter second number",
        value=0.0,
        format="%.2f"
    )

    if st.button("Calculate"):

        result_sub = val_sub_1 - val_sub_2

        st.success(
            f"The Subtraction of {val_sub_1} and {val_sub_2} is: {result_sub:.2f}"
        )

# ==================================================
# Multiplication Logic
# ==================================================

elif user_operator_sel == '*':

    user_input_mul = st.text_input(
        "Enter numbers separated by comma",
        placeholder="2,3,4"
    )

    if st.button("Calculate"):

        result_mul = 1

        user_input_mul = user_input_mul.split(',')
        list_mul = [float(values_mul) for values_mul in user_input_mul]

        for values_mul in list_mul:
            result_mul = result_mul * values_mul

        st.success(f"The result of Multiplication is {result_mul:.2f}")

# ==================================================
# Division Logic
# ==================================================

elif user_operator_sel == '/':

    val_div_1 = st.number_input(
        "Enter first number",
        value=0.0,
        format="%.2f",
        key="div1"
    )

    val_div_2 = st.number_input(
        "Enter second number",
        value=1.0,
        format="%.2f",
        key="div2"
    )

    if st.button("Calculate"):

        if val_div_2 != 0:

            result_div = val_div_1 / val_div_2

            st.success(
                f"The result of Division is: {result_div:.2f}"
            )

        else:
            st.error(
                "Division by Zero is not possible....Please enter a valid Divisor to continue"
            )