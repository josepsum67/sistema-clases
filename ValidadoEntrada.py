class ValidadorEntrada:
    EXPRESION_EMAIL = "@"
    EXPRESION_RUT = "-"

    def validar_email(self, email):
        email = email.strip()
        if self.EXPRESION_EMAIL in email and "." in email and len(email) <= 50:
            return True
        else:
            return False

    def validar_rut(self, rut):
        rut = rut.strip().upper().replace(".", "")
        if self.EXPRESION_RUT not in rut:
            return False
        partes = rut.split("-")
        if len(partes) == 2 and partes[0].isdigit() and len(partes[0]) >= 7 and len(partes[0]) <= 8:
            if len(partes[1]) == 1 and partes[1] in "0123456789K":
                return True
        return False

    def validar_positivo(self, valor):
        if valor > 0:
            return True
        else:
            return False
