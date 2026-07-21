import numpy as np
import torch
from torch import nn

class FluidAnsatzModel(nn.Module):
    def __init__(self, num_particles, num_fluctuations):
        super(FluidAnsatzModel, self).__init__()
        self.num_particles = num_particles
        self.num_fluctuations = num_fluctuations
        self.fluctuation_params = nn.Parameter(torch.randn(num_particles, num_fluctuations))

    def forward(self, equilibrium_distribution, velocity_field):
        """
        Compute the out-of-equilibrium distribution function using the fluid Ansatz.
        Args:
            equilibrium_distribution (torch.Tensor): Equilibrium distribution function, shape (num_particles,).
            velocity_field (torch.Tensor): Velocity field, shape (num_fluctuations,).
        Returns:
            torch.Tensor: Out-of-equilibrium distribution function, shape (num_particles,).
        """
        fluctuation_contribution = torch.matmul(self.fluctuation_params, velocity_field)
        return equilibrium_distribution + fluctuation_contribution

def compute_wall_velocity(equilibrium_distribution, velocity_field, model, alpha):
    """
    Compute the bubble wall velocity using the fluid Ansatz model.
    Args:
        equilibrium_distribution (torch.Tensor): Equilibrium distribution function, shape (num_particles,).
        velocity_field (torch.Tensor): Velocity field, shape (num_fluctuations,).
        model (FluidAnsatzModel): The fluid Ansatz model.
        alpha (float): Strength of the phase transition.
    Returns:
        float: Computed wall velocity.
    """
    out_of_equilibrium_distribution = model(equilibrium_distribution, velocity_field)
    pressure_difference = torch.sum(out_of_equilibrium_distribution - equilibrium_distribution)
    wall_velocity = torch.tanh(alpha * pressure_difference).item()
    return wall_velocity

if __name__ == '__main__':
    # Dummy data for testing
    num_particles = 100
    num_fluctuations = 5
    alpha = 0.01  # Strength of the phase transition

    # Initialize equilibrium distribution and velocity field
    equilibrium_distribution = torch.rand(num_particles)
    velocity_field = torch.rand(num_fluctuations)

    # Initialize the fluid Ansatz model
    model = FluidAnsatzModel(num_particles, num_fluctuations)

    # Compute the wall velocity
    wall_velocity = compute_wall_velocity(equilibrium_distribution, velocity_field, model, alpha)
    print(f"Computed wall velocity: {wall_velocity}")