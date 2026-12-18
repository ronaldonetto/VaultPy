



def password_length(): #Function to ask the user for the password length
    while True:
        try: #
            print("===================================================================")
            print("The password must be at least 8 and at most 70 characters long.\n")
            size = int(input("Enter the desired password length: "))
            if size < 0 or size < 8:# handling incorrect size error
                   print("\nSize not allowed. Enter an integer greater than or equal to 8.")    
                   continue
            if size >=8 or size <=70:
                break # Generate password later
        except ValueError: #Handling typos
            print("This is not a valid integer. Try again.")

def fictitious_credentials():
    credentials = {
        "id_usuario": "1", 
        "nome": "ronaldo",
        "email": "ronaldo@gmail.com",
        "perfil_acesso": "administrador",
        "token_acesso": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.ficticio",
        "ativa": True,
        "permissoes": ["Leitura", "escrita", "exclusao"]    
        }

    print(f"Identificador do usuario: {credentials["id_usuario"]}")

def credentials():
     users = [
         {

         "id_usuario": 1, 
         "nome": "ronaldo",
         "email": "ronaldo@gmail.com",
         "perfil_acesso": "administrador",
         "token_acesso": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.ficticio",
         "ativo": True,
         "permissoes": ["Leitura", "escrita", "exclusao"],    
         },
         {

         "id_usuario": 2, 
         "nome": "roberta",
         "email": "roberta@gmail.com",
         "perfil_acesso": "auxiliar",
         "token_acesso": "eyJhsssdwldfsdfkiJIIsInR5cCI6IkpXVCJ9.ficticio",
         "ativo": True,
         "permissoes": ["Leitura", "escrita"],
         },
         {

         "id_usuario": 3, 
         "nome": "lucas",
         "email": "lucas@gmail.com",
         "perfil_acesso": "contador",
         "token_acesso": "eyJhiruoqpeksclfnfdoIsInR5cCI6IkpXVCJ9.ficticio",
         "ativo": True,
         "permissoes": ["Leitura", "escrita"],    
         }

    ] 

     for u in users:
       perms = ", ".join(u['permissoes'])
       print(f"ID:  {u['id_usuario']} | Nome: {u['nome']} | Perfil: {u['perfil_acesso']} | Ativo {u['ativo']} | Permissoes {perms}")




credentials()