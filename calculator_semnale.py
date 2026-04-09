import streamlit as st
import numpy as np

# Setarea paginii
st.set_page_config(page_title="Calculator Semnale Discrete", layout="centered")

st.title(" Calculator Semnale ")
st.markdown(
    "Acest instrument calculează operațiile de convoluție si corelație  pentru două secvențe discrete.")

# Funcție pentru a prelua si converti sirul introdus de utilizator


def parse_input(input_string):
    try:
        return np.array([float(x.strip()) for x in input_string.split(',') if x.strip()])
    except ValueError:
        return None


# Secțiunea de date de intrare
st.header("1. Introducerea Semnalelor")
col1, col2 = st.columns(2)

with col1:
    x1_input = st.text_input("Semnalul x1(n)", value="1, 3, 1, 0")
with col2:
    x2_input = st.text_input("Semnalul x2(n)", value="0, 4, 2, 1")

# Alegerea operației
st.header("2. Alegerea Operației")
operatie = st.selectbox(
    "Selectează operația dorită:",
    (
        "Convoluție Liniară: x1(n) * x2(n)",
        "Convoluție Circulară (N = max lungime)",
        "Intercorelație: y12(n) = x1(n) ⋆ x2(n)",
        "Intercorelație: y21(n) = x2(n) ⋆ x1(n)",
        "Autocorelație x1",
        "Autocorelație x2"
    )
)

# Butonul de calcul
if st.button("Calculează", type="primary"):
    x1 = parse_input(x1_input)
    x2 = parse_input(x2_input)

    if x1 is None or x2 is None:
        st.error("Format invalid.")
    else:
        st.header("3. Rezultat")

        L1 = len(x1)
        L2 = len(x2)

        if operatie == "Convoluție Liniară: x1(n) * x2(n)":
            y = np.convolve(x1, x2, mode='full')
            formula_text = r"y(n) = x_1(n) * x_2(n)"

        elif operatie == "Convoluție Circulară ":
            N = max(L1, L2)
            # Pad sequences to N
            x1_p = np.pad(x1, (0, max(0, N - L1)))
            x2_p = np.pad(x2, (0, max(0, N - L2)))
            # Circular convolution via FFT
            y = np.real(np.fft.ifft(np.fft.fft(x1_p) * np.fft.fft(x2_p)))
            formula_text = r"y(n) = x_1(n) \circledast x_2(n)"

        elif operatie == "Intercorelație: y12(n) = x1(n) ⋆ x2(n)":
            y = np.convolve(x2, x1[::-1], mode='full')
            formula_text = r"y_{12}(n) = \sum x_1(k) x_2(n+k)"

        elif operatie == "Intercorelație: y21(n) = x2(n) ⋆ x1(n)":
            y = np.convolve(x1, x2[::-1], mode='full')
            formula_text = r"y_{21}(n) = \sum x_2(k) x_1(n+k)"

        elif operatie == "Autocorelație x1":
            y = np.convolve(x1, x1[::-1], mode='full')
            formula_text = r"y_{11}(n) = \sum x_1(k) x_1(n+k)"

        elif operatie == "Autocorelație x2":
            y = np.convolve(x2, x2[::-1], mode='full')
            formula_text = r"y_{22}(n) = \sum x_2(k) x_2(n+k)"

        # Afișarea secvenței numerice
        # Curățăm zecimalele dacă sunt numere întregi
        y_vals = [int(round(val)) if np.isclose(val, round(val))
                  else round(val, 2) for val in y]

        st.latex(formula_text)
        st.markdown(
            f"**Secvența rezultată y(n):** {{ {', '.join(map(str, y_vals))} }}")
# streamlit run calculator_semnale.py
