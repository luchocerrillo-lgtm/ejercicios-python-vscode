import clases

persona = clases.Persona()
persona.setNombre("Carlos")
persona.setApellidos("Pérez")
print(f"La persona es: {persona.getNombre()} {persona.getApellidos()} - {persona.hablar()}")

informatico = clases.Informatico()
informatico.setNombre("Juan")
informatico.setApellidos("García")
print(f"El informático es: {informatico.getNombre()} {informatico.getApellidos()} y sabe: {informatico.getLenguajes()}")

tecnico = clases.TecnicoRedes()
tecnico.setNombre("Raúl")
print(f"Técnico: {tecnico.getNombre()} ({tecnico.auditarRedes}) - Sabe: {tecnico.getLenguajes()}")
