# Decisões técnicas

Registro das escolhas de arquitetura e boas práticas adotadas no projeto.

---


## Arquivo models muito grande e desorganizado

**Problema:** Arquivo models.py com muitos modelos juntos e difícil de entender.

**Solução:** Separar os models em arquivos distintos para cada um, separar os enums em um arquivo separado e colocar ambos na pasta models. Para o alembic conseguir fazer a migração de todos os modelos em conjunto, o diretório virou um pacote com o init.py.

**Antes:** Arquivo models.py contendo todos os modelos orm para migração no alembic.

**Depois:** Pasta models com os modelos separados em arquivos, enums em um arquivo separado e pacote init.py para migração no alembic.


---

