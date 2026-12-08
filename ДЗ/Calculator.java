import java.math.BigDecimal;
import java.math.MathContext;
import java.util.Scanner;

public class Calculator {
    public static void main(String[] args) {
        System.out.println("Консольный калькулятор (+, -, *, /)");
        System.out.println("Введите выражение с пробелами (например, 2.5 * 4) или exit.");

        // Читаем целую строку, чтобы ошибка ввода не повлияла на следующий расчёт.
        try (Scanner input = new Scanner(System.in, "UTF-8")) {
            while (true) {
                System.out.print("> ");
                if (!input.hasNextLine()) {
                    break;
                }

                String line = input.nextLine().trim();
                if (line.equals("exit")) {
                    break;
                }

                // Один или несколько пробельных символов разделяют три части выражения.
                String[] parts = line.split("\\s+");
                if (parts.length != 3) {
                    System.out.println("Ошибка. Формат ввода: число оператор число.");
                    continue;
                }

                try {
                    // Создаём BigDecimal прямо из строки, сохраняя точность ввода.
                    BigDecimal left = new BigDecimal(parts[0]);
                    BigDecimal right = new BigDecimal(parts[2]);
                    System.out.println("Результат: " + calculate(left, parts[1], right));
                } catch (NumberFormatException e) {
                    System.out.println("Ошибка. Введите числа с десятичной точкой.");
                } catch (ArithmeticException | IllegalArgumentException e) {
                    System.out.println("Ошибка. " + e.getMessage());
                }
            }
        }
    }

    // Арифметика отделена от чтения и вывода в консоль.
    private static BigDecimal calculate(
            BigDecimal left, String operator, BigDecimal right) {
        switch (operator) {
            case "+":
                return left.add(right);
            case "-":
                return left.subtract(right);
            case "*":
                return left.multiply(right);
            case "/":
                if (right.signum() == 0) {
                    throw new ArithmeticException("Деление на ноль.");
                }
                // Контекст задаёт 16 значащих цифр при округлении частного.
                return left.divide(right, MathContext.DECIMAL64);
            default:
                throw new IllegalArgumentException("Неизвестный оператор.");
        }
    }
}
