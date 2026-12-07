package aula4;


class Calculos {
    
    public static double calcularDesconto(double valorCompra) {

        if (valorCompra > 200) {
            return valorCompra * 0.10;
        }

        else {
            return 0;
        }

    }

    public static double calcularFrete(double valorCompra) {
 
        if (valorCompra >= 300) {
            return 0;
        }

        else {
            return 25;
        }
    }
        
    public static void imprimirCabecalho() {
        System.out.println("===== Loja META =====");
    }

    
}


public class CompraLoja {
    public static void main(String[] args) {
        double valorCompra = 150.00;
        
        Calculos.imprimirCabecalho();

        double desconto = Calculos.calcularDesconto(valorCompra);
        double frete = Calculos.calcularFrete(valorCompra);
        
        double total = valorCompra - desconto + frete;

        System.out.printf("Valor da compra: %.2f%n", valorCompra);
        System.out.printf("Desconto: %.2f%n", desconto);
        System.out.printf("Frete: %.2f%n", frete);
        System.out.printf("Total: %.2f%n", total);
    }
    
}

