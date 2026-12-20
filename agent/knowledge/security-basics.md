# Fundamentos de segurança

### Vulnerabilidade 
Uma falha ou fraqueza em um código, sistema ou configuração.

###  Ameaça 
 Quem (um atacante) ou o quê (um vírus, um erro) pode explorar essa falha.
 
### Risco
A combinação da probabilidade de isso acontecer com o impacto do estrago.

## Tríade CIA

### Confidencialidade
Só quem tem permissão pode ter acesso, ver a informação

### Integridade
A informação não pode ser alterada, tem de ser original

### Disponibilidade
A informação está disponível quando necessário

## Boas práticas

### Validar entradas e usar consultas parametrizadas:
 Nunca confiar cegamente no que o usuário digita nem misturar dados com comandos SQL.

### Princípio do menor privilégio:
 Dar a cada usuário ou sistema apenas o mínimo de acesso necessário (nada de liberar tudo para todo mundo).

### Proteger senhas e mensagens de erro:
 Nunca guardar senhas em texto claro e não vazar erros internos do
 banco na tela.

### Manter sistemas atualizados: 
Instalar atualizações de segurança para fechar falhas já conhecidas.

### Prática ética: 
Fazer testes de segurança apenas em laboratórios próprios ou sistemas autorizados.

## Falhas comuns (OWASP Top 10)

### Injeção igual do SQL Injection:
Quando mistura as informações do formulário com comandos do banco de dados. 
### Prevenção: 
consultas parametrizadas e validação de entrada.

### Falhas de Autenticação (Força Bruta):
quando o formulário de login permite várias tentativas e senhas fracas( como no servidor de laboratório).
### Prevenção:
Senhas fortes, verificação de 2 etapas, senha com mais de 12 caracteres

### Falhas Criptográficas:
Quando a senha ou dados sensíveis são guardados e enviados sem proteção
### Prevenção: 
usar Hash seguro e HTTPS na comunicação

### Quebra de Controle de Acesso: 
Quando alguém consegue acessar dados ou ações de administrador.
### Prevenção: 
Validar permissões no servidor e aplicar o princípio do menor privilégio.

