from conexao_orm import Base, engine, session
from User import User
from Post import Post

# Criar as Tabelas
Base.metadata.create_all(engine)

# Função para exibir o menu de opções
def show_menu():
    print('''
          ---Menu de opções---
          1. Adicionar usuário
          2. Adicionar post
          3. Consultar usuários e seus posts
          4. Sair
          ''')
    
def add_user():
    print('Adicionando novo usuário')
    name = input('Nome: ')
    email = input('Email: ')
    user = User(name, email)
    session.add(user)
    session.commit()
    print('usuário adicionado com sucesso')
    
def add_post():
    print('Adicionar novo post')
    title = input('Título: ')
    content = input('Conteúdo: ')
    author_id = int(input('Id do autor: '))
    user = session.query(User).filter_by(id=author_id).first()
    if user:
        post = Post(title, content, user)
        session.add(post)
        session.commit()
        print('Post adicionado com sucesso')
    else:
        print('Usuário não encontrado')
        
def query_users_posts():
    users = session.query(User).join(User.posts).order_by(User.name).all()
    for user in users:
        print(f'Usuário: {user.name}, Email: {user.email}')
        for post in user.posts:
            print(f'Post: {post.title}, Conteúdo: {post.content}')