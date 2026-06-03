import { BrowserRouter, Route, Routes } from 'react-router-dom';
import { ProgressProvider } from '@/context/ProgressContext';
import { HomePage } from '@/pages/HomePage';
import { MathHubPage } from '@/pages/MathHubPage';
import { CountingPage } from '@/pages/CountingPage';
import { AdditionPage } from '@/pages/AdditionPage';
import { ReadingHubPage } from '@/pages/ReadingHubPage';
import { SightWordsPage } from '@/pages/SightWordsPage';
import { TrophiesPage } from '@/pages/TrophiesPage';
import { DashboardPage } from '@/pages/DashboardPage';

export default function App() {
  return (
    <ProgressProvider>
      <BrowserRouter>
        <Routes>
          <Route path="/" element={<HomePage />} />
          <Route path="/math" element={<MathHubPage />} />
          <Route path="/math/counting" element={<CountingPage />} />
          <Route path="/math/addition" element={<AdditionPage />} />
          <Route path="/reading" element={<ReadingHubPage />} />
          <Route path="/reading/words" element={<SightWordsPage />} />
          <Route path="/trophies" element={<TrophiesPage />} />
          <Route path="/dashboard" element={<DashboardPage />} />
        </Routes>
      </BrowserRouter>
    </ProgressProvider>
  );
}
