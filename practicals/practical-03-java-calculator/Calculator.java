import java.awt.*;
import java.awt.event.*;
import javax.swing.*;

public class Calculator extends JFrame implements ActionListener {

    private JTextField num1Field, num2Field, resultField;
    private JButton addButton, subtractButton, multiplyButton, divideButton, clearButton;

    public Calculator() {
        setTitle("Simple Calculator");
        setSize(400, 300);
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setLayout(null);

        JLabel num1Label = new JLabel("First Number:");
        num1Label.setBounds(20, 20, 100, 20);
        num1Field = new JTextField();
        num1Field.setBounds(130, 20, 100, 20);

        JLabel num2Label = new JLabel("Second Number:");
        num2Label.setBounds(20, 60, 100, 20);
        num2Field = new JTextField();
        num2Field.setBounds(130, 60, 100, 20);

        JLabel resultLabel = new JLabel("Result:");
        resultLabel.setBounds(20, 100, 100, 20);
        resultField = new JTextField();
        resultField.setBounds(130, 100, 100, 20);

        resultField.setEditable(false);

        addButton = new JButton("Add");
        addButton.setBounds(20, 140, 80, 30);
        subtractButton = new JButton("Subtract");
        subtractButton.setBounds(110, 140, 80, 30);
        multiplyButton = new JButton("Multiply");
        multiplyButton.setBounds(200, 140, 80, 30);
        divideButton = new JButton("Divide");
        divideButton.setBounds(290, 140, 80, 30);
        clearButton = new JButton("Clear");
        clearButton.setBounds(20, 180, 80, 30);

        addButton.addActionListener(this);
        subtractButton.addActionListener(this);
        multiplyButton.addActionListener(this);
        divideButton.addActionListener(this);
        clearButton.addActionListener(this);

        add(num1Label);
        add(num1Field);
        add(num2Label);
        add(num2Field);
        add(resultLabel);
        add(resultField);
        add(addButton);
        add(subtractButton);
        add(multiplyButton);
        add(divideButton);
        add(clearButton);

        setVisible(true);
    }

    public void actionPerformed(ActionEvent e) {
        try {
            double num1 = Double.parseDouble(num1Field.getText());
            double num2 = Double.parseDouble(num2Field.getText());
            double result = 0;

            if (e.getSource() == addButton) {
                result = num1 + num2;
            } else if (e.getSource() == subtractButton) {
                result = num1 - num2;
            } else if (e.getSource() == multiplyButton) {
                result = num1 * num2;
            } else if (e.getSource() == divideButton) {
                if (num2 == 0) {
                    resultField.setText("Cannot divide by zero");
                    return;
                }
                result = num1 / num2;
            } else if (e.getSource() == clearButton) {
                num1Field.setText("");
                num2Field.setText("");
                resultField.setText("");
                return;
            }

            resultField.setText(String.valueOf(result));

        } catch (NumberFormatException ex) {
            resultField.setText("Invalid input");
        }
    }

    public static void main(String[] args) {
        new Calculator();
    }
}
