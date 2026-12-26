// SEUS PROJETOS: um bloco { ... } para cada trabalho.
// area: 0 Design · 1 Identidade Visual · 2 Desenvolvimento · 3 Motion Design
// pasta: nome da pasta dentro de img/projetos/
// arquivos: imagens ou vídeos (.mp4) da pasta, na ordem em que aparecem
// Opcionais (apague se não usar): segmento, ferramentas, cores, link, opiniao (só fala real do cliente)
window.PROJETOS = [
  { area: 0, nome: 'Projeto de design', pasta: 'design-1', titulo: 'O que foi criado',
    texto: 'Desafio, ideia e resultado.', ferramentas: ['Photoshop', 'Illustrator'],
    arquivos: ['1.webp', '2.webp', '3.webp', '4.webp', '5.webp'] },

  { area: 1, nome: 'Best Shape Health Food', pasta: 'best-shape', titulo: 'Identidade visual',
    texto: 'Desafio, ideia e resultado.',
    cores: ['#d998ae', '#4a1830', '#3b2224'], // 2 quadrados de cor + fundo
    arquivos: ['1.webp', '2.webp', '3.webp', '4.webp', '5.webp', '6.webp', '7.webp'] },

  // Desenvolvimento: com 'link', o 1º arquivo é a captura da página inteira
  { area: 2, nome: 'Kalunga', pasta: 'kalunga-hotsite', segmento: 'Varejo', titulo: 'Hotsite Volta às Aulas',
    texto: 'Conte o seu papel, o desafio e o que você desenvolveu.',
    link: 'https://www.kalunga.com.br/hotsite/volta-as-aulas',
    arquivos: ['captura.jpg'] },

  { area: 3, nome: 'Projeto de motion', pasta: 'motion-1', titulo: 'O que foi animado',
    texto: 'Desafio, ideia e resultado.', ferramentas: ['After Effects'],
    arquivos: ['video.mp4', '1.webp', '2.webp'] },
];
