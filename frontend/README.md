# Drug Trial Reduction & Optimization System

An AI-powered web application that analyzes existing clinical trial data to reduce unnecessary trial repetitions, saving time, resources, and accelerating medical research.

## 📋 Project Overview

This is a **B.Tech academic project** focused on healthcare technology and clinical trial optimization. The system uses AI-based analysis to identify redundant trials and provide optimization recommendations.

### 🎯 Key Features

- **AI-Powered Analysis**: Analyze clinical trial data for redundancy and optimization opportunities
- **Interactive Dashboard**: Visualize key metrics and trial statistics
- **Before/After Comparison**: See the impact of optimization on time, cost, and resources
- **Report Generation**: Generate and download academic-style reports
- **Responsive Design**: Modern, accessible UI built with React

### ⚠️ Important Notes

- This is an **academic demonstration project**
- **NO** actual drug creation or molecule design
- **NO** laboratory simulations
- Focus is purely on **trial data analysis and optimization**

## 🏗️ Architecture

This is a full-stack web application with:

- **Frontend**: React + Vite, modern UI with responsive design
- **Backend**: Node.js + Express, RESTful API with file upload support
- **Database**: In-memory mock database (for demonstration)
- **Deployment**: Ready for production deployment

## 🚀 Getting Started

### Prerequisites

- Node.js (v16 or higher)
- npm or yarn
- Git

### Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd imaginecup26
   ```

2. **Backend Setup:**
   ```bash
   cd backend/src
   npm install
   ```

3. **Frontend Setup:**
   ```bash
   cd ../../drug\ trail\ reduction
   npm install
   ```

### Running the Application

1. **Start the Backend Server:**
   ```bash
   cd backend/src
   npm run dev
   ```
   The backend will start on `http://localhost:5000`

2. **Start the Frontend Development Server:**
   ```bash
   cd ../../drug\ trail\ reduction
   npm run dev
   ```
   The frontend will start on `http://localhost:3000`

3. **Access the Application:**
   Open your browser and navigate to `http://localhost:3000`

### Production Build

1. **Build the Frontend:**
   ```bash
   cd drug\ trail\ reduction
   npm run build
   ```

2. **Start Backend in Production:**
   ```bash
   cd backend/src
   npm start
   ```

## 📁 Project Structure

```
imaginecup26/
├── backend/
│   └── src/
│       ├── config/          # Configuration files
│       ├── controllers/     # API route handlers
│       ├── middleware/      # Express middleware
│       ├── routes/          # API routes
│       ├── services/        # Business logic
│       ├── utils/           # Utility functions
│       ├── data/            # Mock database
│       ├── server.js        # Main server file
│       └── package.json
└── drug trail reduction/
    ├── public/              # Static assets
    ├── src/
    │   ├── components/      # Reusable UI components
    │   ├── pages/           # Page components
    │   ├── services/        # API services
    │   ├── styles/          # Global styles
    │   ├── App.jsx          # Main app component
    │   └── main.jsx         # App entry point
    ├── vite.config.js       # Vite configuration
    └── package.json
```

## 🔧 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/health` | Health check |
| POST | `/api/upload` | Upload CSV file |
| POST | `/api/analyze` | Analyze trial data |
| GET | `/api/dashboard` | Get dashboard metrics |
| GET | `/api/comparison` | Get comparison data |
| GET | `/api/reports` | Get reports list |
| GET | `/api/about` | Get project info |

## 🛠️ Technologies Used

### Frontend
- **React 18** - UI framework
- **Vite** - Build tool and dev server
- **React Router** - Client-side routing
- **Recharts** - Data visualization
- **React Icons** - Icon library
- **CSS Modules** - Component styling

### Backend
- **Node.js** - Runtime environment
- **Express.js** - Web framework
- **Multer** - File upload handling
- **CSV Parser** - CSV processing
- **CORS** - Cross-origin resource sharing
- **Helmet** - Security middleware
- **Morgan** - HTTP request logger

## 📊 Data Flow

1. **Upload**: User uploads CSV file containing trial data
2. **Parse**: Backend parses and validates CSV structure
3. **Analyze**: AI engine analyzes data for redundancies and optimization
4. **Store**: Results stored in mock database
5. **Display**: Frontend fetches and displays results via API

## 🔒 Security Features

- Input validation and sanitization
- File type restrictions (CSV only)
- File size limits
- CORS configuration
- Helmet security headers
- Error handling middleware

## 🎨 UI/UX Design

- **Responsive Design**: Works on desktop, tablet, and mobile
- **Accessibility**: WCAG compliant components
- **Modern UI**: Clean, professional interface
- **Loading States**: User feedback during operations
- **Error Handling**: Graceful error messages

## 📈 Performance

- **Lazy Loading**: Components loaded on demand
- **Code Splitting**: Optimized bundle sizes
- **Caching**: API response caching
- **Compression**: Gzip compression enabled

## 🧪 Testing

```bash
# Backend tests
cd backend/src
npm test

# Frontend tests (if implemented)
cd ../../drug\ trail\ reduction
npm test
```

## 🚀 Deployment

### Environment Variables

Create `.env` files in both backend and frontend directories:

**Backend (.env):**
```
PORT=5000
NODE_ENV=production
FRONTEND_URL=https://yourdomain.com
MAX_FILE_SIZE=52428800
```

**Frontend (.env):**
```
VITE_API_URL=https://your-api-domain.com/api
```

### Docker Deployment

```dockerfile
# Build backend
docker build -t drug-trial-backend ./backend

# Build frontend
docker build -t drug-trial-frontend ./frontend

# Run with docker-compose
docker-compose up
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👥 Team

- **Lead Developer**: [Student Name]
- **Data Scientist**: [Student Name]
- **UI/UX Designer**: [Student Name]
- **Research Analyst**: [Student Name]

## 📞 Support

For questions or support, please contact the development team.

---

**Note**: This is an academic project for demonstration purposes. Not intended for production use in real clinical trial environments.
