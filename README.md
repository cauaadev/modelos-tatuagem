# Modelos de site para estúdio de tatuagem

Abra `index.html` para ver os 3 modelos lado a lado (dá para mandar esse link para o cliente escolher).

| Pasta | Ideia | Bom para |
|---|---|---|
| `modelo-1-flash` | A parede do estúdio: papel, letra gótica, flash com preço | Tradicional, old school |
| `modelo-2-portfolio` | Site de artista: bio fixa ao lado, fotos no formato original | Fine line, tatuadora solo |
| `modelo-3-zine` | Fanzine xerox: letra recortada, fita crepe, cartaz de flash day | Estúdio coletivo, público jovem |

## O que deixa o site com cara de verdade

- **Fotos reais dos trabalhos.** É o que mais pesa. Peça as do Instagram do cliente, de preferência já cicatrizadas.
- **Texto na voz do tatuador.** Pergunte como ele começou, o que não faz, como ele fala com o cliente. Escreva em primeira pessoa, curto.
- **Regras de verdade do estúdio:** valor do sinal, valor mínimo, walk-in, retoque. Isso responde a pergunta que todo mundo faz no WhatsApp.
- Não invente depoimento nem nota do Google. Se o cliente quiser, use avaliações reais, com o nome que a pessoa usou.

## Adaptar para um cliente

1. Copie a pasta do modelo escolhido e renomeie com o nome do estúdio.
2. No `index.html`, procure `TROCAR:` — cada comentário marca o que muda (nome, endereço, horário, artistas, preços).
3. Troque o número `5521900000000` pelo WhatsApp do estúdio (só dígitos, com 55 e DDD). Ele aparece em vários links: use "substituir tudo" no editor.
4. Troque o endereço no parâmetro `q=` do mapa pelo endereço real.
5. Atualize o bloco `application/ld+json` no topo (nome, telefone, endereço, horário) — é o que o Google lê.

## Fotos

As fotos que estão nos modelos são do Unsplash (licença gratuita, uso comercial permitido) e servem só para mostrar o modelo ao cliente. **Troque todas pelas fotos do próprio estúdio antes de publicar**: mostrar tatuagem de outra pessoa como se fosse trabalho do estúdio engana o cliente final. As fotos carregam direto do Unsplash, então o modelo precisa de internet para aparecer completo.

Os modelos usam desenhos em SVG no lugar das fotos. Para colocar fotos reais dos trabalhos:

- Crie uma pasta `fotos/` ao lado do `index.html`.
- Peça ao cliente 8 a 12 fotos dos melhores trabalhos (o Instagram dele já tem). Reduza para no máximo ~1600 px e salve em `.jpg` ou `.webp`.
- Na galeria, troque o bloco do desenho por `<img src="fotos/trabalho-1.jpg" alt="Descrição da tattoo" loading="lazy">`.

## Publicar de graça

- **Netlify Drop** (mais rápido): arraste a pasta em https://app.netlify.com/drop.
- **GitHub Pages**: suba a pasta num repositório e ative Pages nas configurações.
- **Cloudflare Pages** ou **Vercel**: também gratuitos para site estático.

Domínio `.com.br` sai em torno de R$ 40 por ano no registro.br.

## Editar os desenhos

Os originais ficam em `_partes/`. Depois de mexer neles, rode `python3 _partes/montar.py` para gerar as pastas de novo. Os desenhos SVG estão em `_partes/desenhos.svg` e entram no lugar de `{{DESENHOS}}` ao montar as páginas.
