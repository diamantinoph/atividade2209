class Departamento:
    def __init__(self, id_departamento, descricao):
        self.id_departamento = id_departamento
        self.descricao = descricao
        self.funcionarios = []

    def adicionar_funcionario(self, funcionario):
        self.funcionarios.append(funcionario)

    def __str__(self):
        return f"Departamento {self.id_departamento} - {self.descricao}"


class Funcionario:
    def __init__(self, id_funcionario, nome, afastado, departamento):
        self.id_funcionario = id_funcionario
        self.nome = nome
        self.afastado = afastado  # True ou False
        self.departamento = departamento

    def atualizar_afastamento(self, status):
        self.afastado = status

    def __str__(self):
        status = "Afastado" if self.afastado else "Ativo"
        return f"Funcionário {self.id_funcionario} - {self.nome} ({status}) | Dep.: {self.departamento.descricao}"



# Criando departamentos
dep1 = Departamento(1, "Recursos Humanos")
dep2 = Departamento(2, "TI")
dep3 = Departamento (3, "ADM")

# Criando funcionários
f1 = Funcionario(101, "Maria", False, dep1)
f2 = Funcionario(102, "João", True, dep1)
f3 = Funcionario(103, "Ana", False, dep2)
f4 = Funcionario(104, "Kleber", False, dep2)
f5 = Funcionario(105, "Sueli", True, dep3)
f6 = Funcionario(106, "Any", True, dep3)
f7 = Funcionario(107, "Rogério", False, dep3)

# Alocando funcionários nos departamentos
dep1.adicionar_funcionario(f1)
dep1.adicionar_funcionario(f2)
dep2.adicionar_funcionario(f3)
dep2.adicionar_funcionario(f4)
dep3.adicionar_funcionario(f5)
dep3.adicionar_funcionario(f6)
dep3.adicionar_funcionario(f7)

# Listando os departamentos e seus funcionários
print(dep1)
for f in dep1.funcionarios:
    print("  ->", f)

print(dep2)
for f in dep2.funcionarios:
    print("  ->", f)
    
print(dep3)
for f in dep3.funcionarios:
    print("  ->", f)

# Atualizando status de afastamento
f1.atualizar_afastamento(True)
print("\nDepois de atualizar afastamento:")
print(f1)

f2.atualizar_afastamento(False)
print("\nDepois de atualizar afastamento:")
print(f2)

f3.atualizar_afastamento(False)
print("\nDepois de atualizar afastamento:")
print(f3)

f4.atualizar_afastamento(False)
print("\nDepois de atualizar afastamento:")
print(f4)

f5.atualizar_afastamento(True)
print("\nDepois de atualizar afastamento:")
print(f5)

f6.atualizar_afastamento(False)
print("\nDepois de atualizar afastamento:")
print(f6)

f7.atualizar_afastamento(False)
print("\nDepois de atualizar afastamento:")
print(f7)
