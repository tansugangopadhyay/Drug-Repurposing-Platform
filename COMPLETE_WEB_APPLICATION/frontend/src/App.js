import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { ToastContainer } from 'react-toastify';
import 'react-toastify/dist/ReactToastify.css';

// Components
import Header from './components/Header';
import Footer from './components/Footer';

// Pages
import Home from './pages/Home';
import Search from './pages/Search';
import Predictions from './pages/Predictions';
import KnowledgeGraph from './pages/KnowledgeGraph';
import About from './pages/About';
import Documentation from './pages/Documentation';

// Context
import { ApiProvider } from './context/ApiContext';

// Styles
import './App.css';

function App() {
  return (
    <ApiProvider>
      <Router>
        <div className="App">
          <Header />
          <main className="main-content">
            <Routes>
              <Route path="/" element={<Home />} />
              <Route path="/search" element={<Search />} />
              <Route path="/predictions" element={<Predictions />} />
              <Route path="/knowledge-graph" element={<KnowledgeGraph />} />
              <Route path="/about" element={<About />} />
              <Route path="/documentation" element={<Documentation />} />
            </Routes>
          </main>
          <Footer />

          <ToastContainer
            position="top-right"
            autoClose={5000}
            hideProgressBar={false}
            newestOnTop={false}
            closeOnClick
            rtl={false}
            pauseOnFocusLoss
            draggable
            pauseOnHover
            theme="light"
          />
        </div>
      </Router>
    </ApiProvider>
  );
}

export default App;