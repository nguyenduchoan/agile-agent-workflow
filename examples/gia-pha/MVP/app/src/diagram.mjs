// Xếp mỗi hồ sơ một lần, thấp hơn tất cả cha/mẹ của chính người đó.
// Các hàng chỉ phục vụ bố cục, không suy ra vai vế từ độ cao trên cây.
export function layout({people, links}) {
  const nodes = new Map(people.map(p => [p.id, {person: p, depth: 0, incoming: 0, children: []}]));
  for (const [parent, child] of links) {
    nodes.get(parent).children.push(nodes.get(child));
    nodes.get(child).incoming++;
  }
  const pending = [...nodes.values()].filter(n => n.incoming === 0);
  const rows = [];
  const singles = [];
  for (const node of pending) {
    if (!node.depth && !node.children.length) {
      singles.push(node.person);
      continue;
    }
    (rows[node.depth] ??= []).push(node.person);
    for (const child of node.children) {
      child.depth = Math.max(child.depth, node.depth + 1);
      if (--child.incoming === 0) pending.push(child);
    }
  }
  return {rows, singles};
}

function member(person, edit) {
  const button = document.getElementById('person-card').content.firstElementChild.cloneNode(true);
  button.dataset.id = person.id;
  button.querySelector('.initial').textContent = [...person.name][0].toLocaleUpperCase('vi');
  button.querySelector('strong').textContent = person.name;
  button.querySelector('small').textContent = 'Mã ' + person.id;
  button.setAttribute('aria-label', 'Sửa tên ' + person.name + ' · ' + person.id);
  button.addEventListener('click', () => edit(person));
  return button;
}

function svg(tag, attrs) {
  const node = document.createElementNS('http://www.w3.org/2000/svg', tag);
  for (const [key, value] of Object.entries(attrs)) node.setAttribute(key, value);
  return node;
}

function drawArrows(canvas, lines, routes) {
  const origin = canvas.getBoundingClientRect();
  const paths = [];
  for (const {parent, child, points} of routes) {
    const boxes = points.map(node => node.getBoundingClientRect());
    let d = '';
    for (let i = 1; i < boxes.length; i++) {
      const a = boxes[i - 1], b = boxes[i];
      const x1 = a.left + a.width / 2 - origin.left;
      const x2 = b.left + b.width / 2 - origin.left;
      const y1 = a.bottom - origin.top;
      const y2 = b.top - origin.top - (i === boxes.length - 1 ? 4 : 0);
      const middle = (y1 + y2) / 2;
      d += (i === 1 ? 'M' : 'L') + x1 + ' ' + y1 +
        ' C' + x1 + ' ' + middle + ' ' + x2 + ' ' + middle + ' ' + x2 + ' ' + y2;
    }
    paths.push(svg('path', {d, 'marker-end': 'url(#arrow)', 'data-parent': parent, 'data-child': child}));
  }
  lines.replaceChildren(...paths);
}

let observer;

export function renderDiagram(tree, edit) {
  observer?.disconnect();
  const diagram = document.getElementById('diagram');
  const {rows, singles} = layout(tree);
  document.getElementById('empty').hidden = tree.people.length > 0;
  document.getElementById('separate').hidden = !singles.length;
  document.getElementById('singles').replaceChildren(...singles.map(p => member(p, edit)));
  diagram.replaceChildren();
  if (!rows.length) return;

  const canvas = document.createElement('div');
  canvas.className = 'layers';
  const cards = new Map();
  const levels = rows.map((people, depth) => {
    const row = document.createElement('div');
    row.className = 'row';
    for (const person of people) {
      const card = member(person, edit);
      cards.set(person.id, {card, depth});
      row.append(card);
    }
    return row;
  });
  const routes = tree.links.map(([parent, child]) => {
    const start = cards.get(parent), end = cards.get(child);
    const points = [start.card];
    // Dành lối cho đường nối vượt hàng để tránh đi xuyên qua hồ sơ khác.
    for (let i = start.depth + 1; i < end.depth; i++) {
      const gap = document.createElement('span');
      levels[i].append(gap);
      points.push(gap);
    }
    points.push(end.card);
    return {parent, child, points};
  });
  const drawing = svg('svg', {class: 'arrows', 'aria-hidden': 'true'});
  const arrow = svg('marker', {id: 'arrow', orient: 'auto', markerWidth: 7, markerHeight: 7, refX: 5, refY: 3});
  arrow.append(svg('path', {d: 'M1 1L5 3L1 5'}));
  const lines = svg('g', {});
  drawing.append(arrow, lines);
  canvas.append(drawing, ...levels);
  diagram.append(canvas);
  const redraw = () => drawArrows(canvas, lines, routes);
  redraw();
  observer = new ResizeObserver(redraw);
  observer.observe(canvas);
  for (const {card} of cards.values()) observer.observe(card);
}
