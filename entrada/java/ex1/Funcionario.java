
import java.util.Scanner;

public class Funcionario {
    String nome;
    int idade;
    double salarioB;

    Scanner teclado = new Scanner(System.in);

    // Construtor
    public Funcionario(String nome, int idade, double salarioB) {
        this.nome = nome;
        this.idade = idade;
        this.salarioB = salarioB;
    }

    // Métodos
    public void cadastrar_funcionario() {
        System.out.printf("Funcionário %s cadastrado%n", nome);
    }

    public void cadastrar_salario() {
        System.out.print("Digite o novo salário: R$ ");
        salarioB = teclado.nextDouble();
    }

    public void ver_salario() {
        System.out.printf("Salário: R$ %.2f%n", salarioB);
    }

    public void ver_idade() {
        System.out.printf("Idade: %d%n", idade);
    }

    public static void main(String[] args) {
        Funcionario pietro = new Funcionario("Pietro", 54, 10000);

        pietro.cadastrar_funcionario();
        pietro.cadastrar_salario();
        pietro.ver_salario();
        pietro.ver_idade();
    }
}
