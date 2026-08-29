import { render, screen } from "@testing-library/react";
import App from "./App";

test("renders application heading", () => {
  render(<App />);
  expect(screen.getByText("Resume Intelligence Platform")).toBeInTheDocument();
  expect(screen.getByText("Analyze Your Resume")).toBeInTheDocument();
});
