CREATE TABLE chamados (assunto TEXT, status TEXT);
INSERT INTO chamados VALUES
  ('Wi-Fi desconecta', 'open'),
  ('Troca de teclado', 'closed'),
  ('Impressora sem papel', 'open');
SELECT status, COUNT(*) AS total FROM chamados GROUP BY status;
