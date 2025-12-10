import { render, screen } from "@testing-library/react";
import { Hero } from "@/components/Hero";

describe("Hero", () => {
  it("renders CTA", () => {
    render(<Hero />);
    expect(screen.getByText(/Launch Analytics Dashboard/)).toBeInTheDocument();
  });
});
