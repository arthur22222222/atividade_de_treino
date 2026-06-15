class Livro:
    def __init__(self, titulo, autor, ano, sinopse)
        self.titulo = titulo
        self.autor  = autor
        self.ano = ano 
        self.sinopse = sinopse
        self.__download = 0 
    def exibir (self):
        print(
            f"Titulo:{self.titulo}\nAutor{self.autor}\nDownload{self.__download}"
        )
    def baixar(self):
        self.__download +=  1
    
    @property
    def donwload(self)
        return self.__donwload