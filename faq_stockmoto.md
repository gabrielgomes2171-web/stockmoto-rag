# FAQ – StockMoto

StockMoto é um sistema web e mobile de controle de estoque, vendas e oficina para lojas
de motocicletas, peças e acessórios. Este FAQ reúne as dúvidas mais comuns de clientes,
vendedores e administradores do sistema.

## 1. Sobre o sistema

P: O que é o StockMoto?
R: O StockMoto é um sistema de gestão para lojas de motos. Ele controla o estoque de motocicletas novas e seminovas, peças e acessórios, registra vendas, ordens de serviço da oficina e gera relatórios de desempenho da loja.

P: Para quem o StockMoto foi feito?
R: Para concessionárias pequenas e médias, lojas de peças e oficinas de motos. O sistema tem três perfis de acesso: Administrador, Vendedor e Mecânico.

P: Em quais dispositivos o StockMoto funciona?
R: O StockMoto funciona no navegador (Chrome, Edge ou Firefox atualizados) em computadores e também possui aplicativo para Android. A versão para iPhone (iOS) ainda está em desenvolvimento.

P: O StockMoto funciona sem internet?
R: Não. O sistema precisa de conexão com a internet para sincronizar o estoque em tempo real. Se a conexão cair, o aplicativo Android guarda as consultas abertas na tela, mas não permite registrar vendas até a conexão voltar.

## 2. Cadastro e acesso

P: Como faço para criar uma conta?
R: A conta da loja é criada pelo administrador na página de cadastro, informando CNPJ, nome da loja, e-mail e telefone. Depois disso, o administrador cadastra os vendedores e mecânicos no menu Configurações > Usuários.

P: Esqueci minha senha. O que eu faço?
R: Na tela de login, clique em "Esqueci minha senha" e informe o e-mail cadastrado. Você receberá um link para criar uma nova senha, válido por 30 minutos. Se o e-mail não chegar, verifique a caixa de spam ou peça ao administrador da loja para redefinir o acesso.

P: Quais são os perfis de usuário e o que cada um pode fazer?
R: O Administrador acessa tudo, inclusive relatórios financeiros e cadastro de usuários. O Vendedor consulta o estoque, cria orçamentos e registra vendas. O Mecânico abre e fecha ordens de serviço e dá baixa nas peças usadas na oficina.

## 3. Estoque

P: Como cadastro uma moto no estoque?
R: No menu Estoque > Motos, clique em "Nova moto" e preencha marca, modelo, ano, cor, cilindrada, quilometragem, número do chassi, placa (se seminova), preço de custo e preço de venda. O chassi é obrigatório e não pode se repetir.

P: Como cadastro peças e acessórios?
R: No menu Estoque > Peças, clique em "Nova peça" e informe código, descrição, marca, modelos de moto compatíveis, quantidade, estoque mínimo e preço. Também é possível importar uma planilha CSV com várias peças de uma vez.

P: O sistema avisa quando uma peça está acabando?
R: Sim. Quando a quantidade de uma peça fica igual ou abaixo do estoque mínimo cadastrado, o StockMoto mostra um alerta no painel inicial e envia uma notificação para o administrador.

P: Consigo controlar o estoque de mais de uma loja?
R: Sim, no plano Pro. É possível cadastrar filiais e transferir motos e peças entre elas pelo menu Estoque > Transferências. No plano Básico o controle é de apenas uma loja.

P: Posso usar leitor de código de barras?
R: Sim. O StockMoto aceita leitores de código de barras USB no computador e também usa a câmera do celular no aplicativo Android para ler o código das peças.

## 4. Vendas e oficina

P: Como registro uma venda?
R: Em Vendas > Nova venda, selecione o cliente (ou cadastre um novo), adicione as motos ou peças, escolha a forma de pagamento e confirme. O estoque é atualizado automaticamente e o sistema gera o comprovante da venda.

P: Quais formas de pagamento o sistema registra?
R: Dinheiro, Pix, cartão de débito, cartão de crédito (à vista ou parcelado) e financiamento. O StockMoto apenas registra a forma de pagamento; ele não processa pagamentos nem cobra o cliente.

P: O StockMoto emite nota fiscal?
R: Não diretamente. O StockMoto exporta os dados da venda em XML para o sistema emissor de nota fiscal da loja. A emissão de nota fiscal integrada está prevista para uma versão futura.

P: Como funciona a ordem de serviço da oficina?
R: O mecânico abre a ordem de serviço com os dados do cliente e da moto, descreve o problema, adiciona as peças e a mão de obra. Ao fechar a ordem, as peças usadas saem do estoque e o valor total é enviado para o caixa.

P: Posso cancelar uma venda?
R: Sim, apenas o Administrador pode cancelar vendas, em Vendas > Histórico. Ao cancelar, os itens voltam ao estoque e o cancelamento fica registrado com data, hora e motivo.

## 5. Relatórios

P: Quais relatórios o StockMoto oferece?
R: Relatório de vendas por período, vendas por vendedor, motos paradas há mais de 90 dias, peças mais vendidas, curva ABC de estoque e faturamento da oficina. Todos podem ser exportados em PDF ou Excel.

P: O sistema faz previsão de vendas?
R: Sim, no plano Pro. O módulo de previsão usa o histórico de vendas dos últimos 12 meses para sugerir quantas peças comprar para o próximo mês.

## 6. Planos, suporte e segurança

P: Quanto custa o StockMoto?
R: O plano Básico custa R$ 89,90 por mês, para uma loja e até 3 usuários. O plano Pro custa R$ 189,90 por mês, com filiais, usuários ilimitados e previsão de vendas. Os dois planos têm 14 dias de teste grátis.

P: Como cancelo minha assinatura?
R: O administrador pode cancelar a qualquer momento em Configurações > Assinatura. Não há multa. Os dados ficam disponíveis para exportação por 30 dias após o cancelamento.

P: Como entro em contato com o suporte?
R: Pelo chat dentro do sistema ou pelo e-mail suporte@stockmoto.app, de segunda a sexta, das 8h às 18h. Clientes do plano Pro também têm atendimento por WhatsApp.

P: Meus dados estão seguros?
R: Sim. A conexão é criptografada (HTTPS), as senhas são guardadas com hash, é feito backup automático diário e o sistema segue a LGPD. Cada loja só enxerga os próprios dados.

P: Posso exportar meus dados?
R: Sim. Em Configurações > Exportar dados, o administrador baixa o estoque, clientes e vendas em planilhas Excel ou CSV.
