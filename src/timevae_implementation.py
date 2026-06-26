"""
TimeVAE Implementation for Data Extension Notebook
Complete implementation ready to copy into Jupyter cells
"""

import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import Dataset, DataLoader
import numpy as np

class TimeSeriesVAE(nn.Module):
    """
    Variational Autoencoder for Time Series

    Learns compressed latent representation and generates synthetic sequences
    """

    def __init__(self, input_dim, hidden_dim=64, latent_dim=32, num_layers=2):
        super(TimeSeriesVAE, self).__init__()

        self.input_dim = input_dim
        self.hidden_dim = hidden_dim
        self.latent_dim = latent_dim

        # Encoder
        self.encoder_lstm = nn.LSTM(input_dim, hidden_dim, num_layers,
                                    batch_first=True, dropout=0.2 if num_layers > 1 else 0)
        self.fc_mu = nn.Linear(hidden_dim, latent_dim)
        self.fc_logvar = nn.Linear(hidden_dim, latent_dim)

        # Decoder
        self.fc_decode = nn.Linear(latent_dim, hidden_dim)
        self.decoder_lstm = nn.LSTM(hidden_dim, hidden_dim, num_layers,
                                    batch_first=True, dropout=0.2 if num_layers > 1 else 0)
        self.fc_out = nn.Linear(hidden_dim, input_dim)

    def encode(self, x):
        _, (hidden, _) = self.encoder_lstm(x)
        hidden = hidden[-1]
        return self.fc_mu(hidden), self.fc_logvar(hidden)

    def reparameterize(self, mu, logvar):
        std = torch.exp(0.5 * logvar)
        eps = torch.randn_like(std)
        return mu + eps * std

    def decode(self, z, seq_len):
        hidden = self.fc_decode(z)
        hidden_seq = hidden.unsqueeze(1).repeat(1, seq_len, 1)
        lstm_out, _ = self.decoder_lstm(hidden_seq)
        return self.fc_out(lstm_out)

    def forward(self, x):
        mu, logvar = self.encode(x)
        z = self.reparameterize(mu, logvar)
        return self.decode(z, x.shape[1]), mu, logvar

    def generate(self, n_samples, seq_len):
        self.eval()
        with torch.no_grad():
            z = torch.randn(n_samples, self.latent_dim)
            return self.decode(z, seq_len)


def vae_loss(recon_x, x, mu, logvar, beta=1.0):
    """VAE Loss Function"""
    recon_loss = nn.functional.mse_loss(recon_x, x, reduction='sum')
    kl_loss = -0.5 * torch.sum(1 + logvar - mu.pow(2) - logvar.exp())
    return recon_loss + beta * kl_loss, recon_loss, kl_loss


class TimeSeriesDataset(Dataset):
    """PyTorch Dataset for sequences"""
    def __init__(self, sequences):
        self.sequences = torch.FloatTensor(sequences)

    def __len__(self):
        return len(self.sequences)

    def __getitem__(self, idx):
        return self.sequences[idx]


# For use in notebook - just import and run!
